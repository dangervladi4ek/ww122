from django import forms
from django.contrib.auth.models import User

from products.models import Product
from .models import Order

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'description',
            'manufacturer',
            'supplier',
            'price',
            'unit',
            'quantity',
            'discount',
            'image',
        ]

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['client', 'product', 'quantity', 'status']

        widgets = {
            'client': forms.Select(attrs={'class': 'form-control'}),
            'product': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

        labels = {
            'client': 'Клиент',
            'product': 'Книга',
            'quantity': 'Количество',
            'status': 'Статус',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['client'].queryset = User.objects.filter(
            is_superuser=False
        ).order_by('username')

        self.fields['product'].queryset = Product.objects.filter(
            quantity__gt=0
        ).order_by('name')


class ClientOrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['product', 'quantity']

        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

        labels = {
            'product': 'Книга',
            'quantity': 'Количество',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['product'].queryset = Product.objects.filter(
            quantity__gt=0
        ).order_by('name')