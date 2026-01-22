from django.db import models
from django.contrib.auth import get_user_model
from transactions.models import Category

User = get_user_model()


class Budget(models.Model):
    """Monthly budgets for categories"""
    PERIOD_CHOICES = [
        ('WEEKLY', 'Weekly'),
        ('MONTHLY', 'Monthly'),
        ('YEARLY', 'Yearly'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='budgets')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='budgets')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    period = models.CharField(max_length=10, choices=PERIOD_CHOICES, default='MONTHLY')
    start_date = models.DateField()
    end_date = models.DateField()
    alert_threshold = models.IntegerField(default=80, help_text="Alert when % of budget is used")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-start_date']
        unique_together = ['user', 'category', 'start_date']
        
    def __str__(self):
        return f"{self.category.name} - {self.amount} ({self.period})"
    
    def get_spent_amount(self):
        """Calculate total spent in this budget period"""
        from transactions.models import Transaction
        spent = Transaction.objects.filter(
            user=self.user,
            category=self.category,
            transaction_type='EXPENSE',
            date__gte=self.start_date,
            date__lte=self.end_date
        ).aggregate(total=models.Sum('amount'))['total'] or 0
        return spent
    
    def get_remaining_amount(self):
        """Calculate remaining budget"""
        return self.amount - self.get_spent_amount()
    
    def get_percentage_used(self):
        """Calculate percentage of budget used"""
        if self.amount == 0:
            return 0
        return (self.get_spent_amount() / self.amount) * 100
    
    def is_over_budget(self):
        """Check if budget is exceeded"""
        return self.get_spent_amount() > self.amount
    
    def should_alert(self):
        """Check if alert threshold is reached"""
        return self.get_percentage_used() >= self.alert_threshold


class BudgetAlert(models.Model):
    """Alerts for budget threshold breaches"""
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, related_name='alerts')
    alert_type = models.CharField(
        max_length=20,
        choices=[
            ('THRESHOLD', 'Threshold Reached'),
            ('EXCEEDED', 'Budget Exceeded'),
        ]
    )
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.budget.category.name} - {self.alert_type}"