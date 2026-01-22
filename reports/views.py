from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Q
from datetime import datetime, timedelta
from transactions.models import Transaction


@login_required
def reports_home(request):
    """Reports homepage with income/expense analysis"""
    user = request.user
    today = datetime.now().date()
    
    # Get date range from query parameters (default: current month)
    start_date_str = request.GET.get('start_date')
    end_date_str = request.GET.get('end_date')
    
    if start_date_str and end_date_str:
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
        except:
            start_date = today.replace(day=1)
            end_date = today
    else:
        start_date = today.replace(day=1)
        end_date = today
    
    # Get all transactions in date range
    transactions = Transaction.objects.filter(
        user=user,
        date__gte=start_date,
        date__lte=end_date
    )
    
    # Income stats
    income = transactions.filter(transaction_type='INCOME').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    # Expense stats
    expenses = transactions.filter(transaction_type='EXPENSE').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    # Income by category
    income_by_category = transactions.filter(
        transaction_type='INCOME'
    ).values('category__name', 'category__icon', 'category__color').annotate(
        total=Sum('amount')
    ).order_by('-total')
    
    # Expense by category
    expenses_by_category = transactions.filter(
        transaction_type='EXPENSE'
    ).values('category__name', 'category__icon', 'category__color').annotate(
        total=Sum('amount')
    ).order_by('-total')
    
    # Monthly data for the last 6 months
    monthly_data = []
    for i in range(5, -1, -1):
        month_start = today.replace(day=1) - timedelta(days=i*30)
        if i == 0:
            month_start = today.replace(day=1)
        
        month_income = transactions.filter(
            transaction_type='INCOME',
            date__year=month_start.year,
            date__month=month_start.month
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        month_expense = transactions.filter(
            transaction_type='EXPENSE',
            date__year=month_start.year,
            date__month=month_start.month
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        monthly_data.append({
            'month': month_start.strftime('%B'),
            'income': month_income,
            'expense': month_expense,
            'net': month_income - month_expense,
        })
    
    context = {
        'start_date': start_date,
        'end_date': end_date,
        'income': income,
        'expenses': expenses,
        'net': income - expenses,
        'income_by_category': income_by_category,
        'expenses_by_category': expenses_by_category,
        'monthly_data': monthly_data,
        'transaction_count': transactions.count(),
    }
    
    return render(request, 'reports/reports_home.html', context)