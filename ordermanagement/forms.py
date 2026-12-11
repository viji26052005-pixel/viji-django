from django import forms
from .models import Customer,order
class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'
        widgets = {
            "customer_name": forms.TextInput(attrs={"class": "form-control"}),
            "orderyear": forms.NumberInput(attrs={"class": "form-control"}),
    
        }

class OrderForm(forms.ModelForm):
    class Meta:
        model = order
        fields = ['customer_reference', 'product_reference', 'order_number', 'order_date', 'quantity']