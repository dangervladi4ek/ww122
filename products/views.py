from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from accounts.roles import get_user_role
from .forms import ProductForm
from .models import Product


@login_required
def product_list(request):
    products = Product.objects.select_related(
        'category',
        'manufacturer',
        'supplier',
        'unit',
    ).all()

    user_role = get_user_role(request.user)

    return render(request, 'products/product_list.html', {
        'products': products,
        'user_role': user_role,
    })


@login_required
def product_create(request):
    user_role = get_user_role(request.user)

    if user_role not in ['admin', 'manager']:
        messages.error(request, 'У вас нет прав для добавления книг.')
        return redirect('products:product_list')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Книга успешно добавлена.')
            return redirect('products:product_list')
    else:
        form = ProductForm()

    return render(request, 'products/product_form.html', {
        'form': form,
        'title': 'Добавить книгу',
        'user_role': user_role,
    })


@login_required
def product_update(request, pk):
    user_role = get_user_role(request.user)

    if user_role not in ['admin', 'manager']:
        messages.error(request, 'У вас нет прав для редактирования книг.')
        return redirect('products:product_list')

    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            messages.success(request, 'Книга успешно обновлена.')
            return redirect('products:product_list')
    else:
        form = ProductForm(instance=product)

    return render(request, 'products/product_form.html', {
        'form': form,
        'title': 'Редактировать книгу',
        'product': product,
        'user_role': user_role,
    })


@login_required
def product_delete(request, pk):
    user_role = get_user_role(request.user)

    if user_role not in ['admin', 'manager']:
        messages.error(request, 'У вас нет прав для удаления книг.')
        return redirect('products:product_list')

    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Книга успешно удалена.')
        return redirect('products:product_list')

    return render(request, 'products/product_confirm_delete.html', {
        'product': product,
        'user_role': user_role,
    })