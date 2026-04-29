from django import forms
from .models import Product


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

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем подсказки к полям
        self.fields['price'].help_text = 'Цена в рублях'
        self.fields['discount'].help_text = 'Скидка в процентах (0-100)'
        self.fields['quantity'].help_text = 'Количество на складе (не может быть отрицательным)'
        self.fields['image'].help_text = 'Обложка (опционально, не больше 300x200 пикселей)'

    def clean_image(self):
        image = self.cleaned_data.get('image')
        # TODO(student): проверка размера обложки (например, не больше 300x200) и/или
        # уменьшение через Pillow (раньше логика была здесь; восстановите при необходимости).
        return image
