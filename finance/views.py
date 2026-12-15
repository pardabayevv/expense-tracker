from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *


@login_required()
def category_list(request):
    categories = Category.objects.filter(user=request.user)
    ctx = {
        'categories': categories
    }
    return render(request, 'finance/category_list.html', ctx)


@login_required()
def category_create(request):
    category = Category(user=request.user)
    form = CategoryForm(request.POST or None, instance=category)
    if request.POST and form.is_valid():
        form.save()
        return redirect('category_list')
    ctx = {
        'form': form
    }
    return render(request, 'finance/category_form.html', ctx)