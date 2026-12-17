from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Category, Account, Transaction
from .forms import CategoryForm, AccountForm


# CATEGORY
@login_required
def category_list(request):
    categories = Category.objects.filter(user=request.user)
    return render(request, 'finance/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    category = Category(user=request.user)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'finance/category_form.html', {'form': form})


@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'finance/category_form.html', {'form': form})


# ACCOUNT
@login_required
def account_list(request):
    accounts = Account.objects.filter(user=request.user)
    return render(request, 'finance/account_list.html', {'accounts': accounts})


@login_required
def account_create(request):
    account = Account(user=request.user)
    form = AccountForm(request.POST or None, instance=account)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('account_list')
    return render(request, 'finance/account_form.html', {'form': form})


@login_required
def account_update(request, pk):
    account = get_object_or_404(Account, pk=pk, user=request.user)
    form = AccountForm(request.POST or None, instance=account)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('account_list')
    return render(request, 'finance/account_form.html', {'form': form})