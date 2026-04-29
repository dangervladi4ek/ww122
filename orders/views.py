from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from accounts.roles import get_user_role
from .forms import ClientOrderForm, OrderForm
from .models import Order


@login_required
def order_list(request):
    user_role = get_user_role(request.user)

    if user_role in ['admin', 'manager']:
        orders = Order.objects.select_related(
            'client',
            'product'
        ).all()

    elif user_role == 'client':
        orders = Order.objects.select_related(
            'client',
            'product'
        ).filter(client=request.user)

    else:
        messages.error(request, 'У вас нет прав для просмотра заказов.')
        return redirect('products:product_list')

    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'user_role': user_role,
    })


@login_required
def order_create(request):
    user_role = get_user_role(request.user)

    if user_role not in ['admin', 'manager', 'client']:
        messages.error(request, 'У вас нет прав для создания заказа.')
        return redirect('products:product_list')

    if request.method == 'POST':
        if user_role in ['admin', 'manager']:
            form = OrderForm(request.POST)
        else:
            form = ClientOrderForm(request.POST)

            if form.is_valid():
                order = form.save(commit=False)

            if user_role == 'client':
                order.client = request.user
                order.status = 'new'

                order.save()

                messages.success(request, 'Заказ успешно создан.')
                return redirect('orders:order_list')

    else:
        if user_role in ['admin', 'manager']:
            form = OrderForm()
        else:
            form = ClientOrderForm()

    return render(request, 'orders/order_form.html', {
        'form': form,
        'title': 'Создать заказ',
        'user_role': user_role,
    })


@login_required
def order_update(request, pk):
    user_role = get_user_role(request.user)

    order = get_object_or_404(
        Order.objects.select_related('client', 'product'),
        pk=pk
    )

    if user_role == 'client' and order.client != request.user:
        messages.error(request, 'Вы можете редактировать только свои заказы.')
        return redirect('orders:order_list')

    if user_role not in ['admin', 'manager', 'client']:
        messages.error(request, 'У вас нет прав для редактирования заказа.')
        return redirect('orders:order_list')

    if request.method == 'POST':
        if user_role in ['admin', 'manager']:
            form = OrderForm(request.POST, instance=order)
        else:
            form = ClientOrderForm(request.POST, instance=order)

        if form.is_valid():
            updated_order = form.save(commit=False)

            if user_role == 'client':
                updated_order.client = request.user
                updated_order.status = order.status

            updated_order.save()

            messages.success(request, 'Заказ успешно обновлён.')
            return redirect('orders:order_list')

    else:
        if user_role in ['admin', 'manager']:
            form = OrderForm(instance=order)
        else:
            form = ClientOrderForm(instance=order)

    return render(request, 'orders/order_form.html', {
        'form': form,
        'title': 'Редактировать заказ',
        'order': order,
        'user_role': user_role,
    })


@login_required
def order_delete(request, pk):
    user_role = get_user_role(request.user)

    order = get_object_or_404(
        Order.objects.select_related('client', 'product'),
        pk=pk
    )

    if user_role == 'client' and order.client != request.user:
        messages.error(request, 'Вы можете удалять только свои заказы.')
        return redirect('orders:order_list')

    if user_role not in ['admin', 'manager', 'client']:
        messages.error(request, 'У вас нет прав для удаления заказа.')
        return redirect('orders:order_list')

    if request.method == 'POST':
        order.delete()
        messages.success(request, 'Заказ успешно удалён.')
        return redirect('orders:order_list')

    return render(request, 'orders/order_confirm_delete.html', {
        'order': order,
        'user_role': user_role,
    })