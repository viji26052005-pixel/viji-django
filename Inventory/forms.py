# from django.forms import ModelForm
from django import forms
from .models import *
class Productform(forms.ModelForm):
  class Meta:
    model=Product
    fields ='__all__'

    widgets={
        "productname":forms.TextInput(attrs={"class":"form-control","style":"width:50%"}),
        "productcode":forms.TextInput(attrs={"class":"form-control"}),
        "price":forms.NumberInput(attrs={"class":"form-control"}),
        "gst":forms.NumberInput(attrs={"class":"form-control"})


          }