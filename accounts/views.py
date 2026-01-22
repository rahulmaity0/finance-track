from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, get_user_model
from django.contrib import messages
from django.db.models import Sum, Q
from datetime import datetime, timedelta
from transactions.models import Transaction, Account
from budgets.models import Budget
from .forms import UserRegistrationForm, UserProfileForm

User = get_user_model()


@login_required
def dashboard(request):
    """Main dashboard view"""
    user = request.user
    
    # Get current month data
    today = datetime.now().date()
    start_of_month = today.replace(day=1)
    
    # Calculate total balance across all accounts
    accounts = Account.objects.filter(user=user, is_active=True)
    total_balance = accounts.aggregate(total=Sum('balance'))['total'] or 0
    
    # Get this month's income and expenses
    this_month_income = Transaction.objects.filter(
        user=user,
        transaction_type='INCOME',
        date__gte=start_of_month,
        date__lte=today
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    this_month_expenses = Transaction.objects.filter(
        user=user,
        transaction_type='EXPENSE',
        date__gte=start_of_month,
        date__lte=today
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    # Recent transactions
    recent_transactions = Transaction.objects.filter(user=user)[:10]
    
    # Active budgets
    active_budgets = Budget.objects.filter(
        user=user,
        is_active=True,
        start_date__lte=today,
        end_date__gte=today
    )
    
    context = {
        'total_balance': total_balance,
        'this_month_income': this_month_income,
        'this_month_expenses': this_month_expenses,
        'net_income': this_month_income - this_month_expenses,
        'accounts': accounts,
        'recent_transactions': recent_transactions,
        'active_budgets': active_budgets,
    }
    
    return render(request, 'dashboard.html', context)


def register(request):
    """User registration view - creates new user account"""
    # Redirect if already logged in
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to FinanceTrack.')
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    """User profile view - view and update user information"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
    
    context = {
        'form': form,
        'user': request.user,
    }
    return render(request, 'accounts/profile.html', context)