from django import forms
from .models import Category, Brand, Product,ProductImage


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'slug', 'parent']

class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = ['name', 'slug', 'logo']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'slug',
            'description',
            'price',
            'stock',
            'category',
            'brand',
            'image',
            'is_active'
        ]

class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ['image', 'is_main', 'alt_text']

class OrderForm(forms.ModelForm):
    class Meta:
        model = __import__('shop').models.Order
        fields = ['full_name', 'email', 'address', 'city']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
