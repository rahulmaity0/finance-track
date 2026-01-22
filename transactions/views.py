from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Transaction, Account, Category
from .forms import AccountForm, CategoryForm, TransactionForm


@login_required
def transaction_list(request):
    """List all transactions"""
    transactions = Transaction.objects.filter(user=request.user)
    return render(request, 'transactions/transaction_list.html', {'transactions': transactions})


@login_required
def transaction_create(request):
    """Create new transaction"""
    if request.method == 'POST':
        form = TransactionForm(request.user, request.POST, request.FILES)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            messages.success(request, 'Transaction created successfully!')
            return redirect('dashboard')
    else:
        form = TransactionForm(request.user)
    
    return render(request, 'transactions/transaction_form.html', {'form': form, 'title': 'Add Transaction'})


@login_required
def transaction_update(request, pk):
    """Update existing transaction"""
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = TransactionForm(request.user, request.POST, request.FILES, instance=transaction)
        if form.is_valid():
            form.save()
            messages.success(request, 'Transaction updated successfully!')
            return redirect('transactions:list')
    else:
        form = TransactionForm(request.user, instance=transaction)
    
    return render(request, 'transactions/transaction_form.html', {'form': form, 'title': 'Edit Transaction'})


@login_required
def transaction_delete(request, pk):
    """Delete transaction"""
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == 'POST':
        transaction.delete()
        messages.success(request, 'Transaction deleted!')
        return redirect('transactions:list')
    return render(request, 'transactions/transaction_confirm_delete.html', {'transaction': transaction})


@login_required
def account_list(request):
    """List all accounts"""
    accounts = Account.objects.filter(user=request.user)
    return render(request, 'transactions/account_list.html', {'accounts': accounts})


@login_required
def account_create(request):
    """Create new account"""
    if request.method == 'POST':
        form = AccountForm(request.POST)
        if form.is_valid():
            account = form.save(commit=False)
            account.user = request.user
            account.save()
            messages.success(request, 'Account created successfully!')
            return redirect('transactions:account_list')
    else:
        form = AccountForm()
    
    return render(request, 'transactions/account_form.html', {'form': form, 'title': 'Add Account'})


@login_required
def category_list(request):
    """List all categories"""
    categories = Category.objects.filter(user=request.user)
    return render(request, 'transactions/category_list.html', {'categories': categories})


@login_required
def account_update(request, pk):
    """Update existing account"""
    account = get_object_or_404(Account, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = AccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account updated successfully!')
            return redirect('transactions:account_list')
    else:
        form = AccountForm(instance=account)
    
    return render(request, 'transactions/account_form.html', {'form': form, 'title': 'Edit Account'})


@login_required
def account_delete(request, pk):
    """Delete account"""
    account = get_object_or_404(Account, pk=pk, user=request.user)
    if request.method == 'POST':
        account.delete()
        messages.success(request, 'Account deleted!')
        return redirect('transactions:account_list')
    return render(request, 'transactions/account_confirm_delete.html', {'account': account})


@login_required
def category_create(request):
    """Create new category"""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, 'Category created successfully!')
            return redirect('transactions:category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'transactions/category_form.html', {'form': form, 'title': 'Add Category'})


@login_required
def category_update(request, pk):
    """Update existing category"""
    category = get_object_or_404(Category, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('transactions:category_list')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'transactions/category_form.html', {'form': form, 'title': 'Edit Category'})


@login_required
def category_delete(request, pk):
    """Delete category"""
    category = get_object_or_404(Category, pk=pk, user=request.user)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted!')
        return redirect('transactions:category_list')
    return render(request, 'transactions/category_confirm_delete.html', {'category': category})