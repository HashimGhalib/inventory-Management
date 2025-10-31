from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, InventoryItem, Category, SoldOutItems, Products


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class UserForm(forms.ModelForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(label='First Name', max_length=200, required=True)
    last_name = forms.CharField(label='LastName', max_length=200, required=True)
    address = forms.CharField(label='Address', max_length=200, required=True)

    class Meta:
        model = Profile
        fields = ['email', 'first_name', 'last_name', 'age', 'phone_number', 'address', 'city', 'active']
        widgets = {
            # "address": forms.Textarea()
        }


class InventoryItemForm(forms.ModelForm):
    category = forms.ModelChoiceField(queryset=Category.objects.all(), initial=0)
    price = forms.DecimalField(max_digits=15, decimal_places=2, widget=forms.NumberInput(attrs={'readonly': 'readonly'}))

    class Meta:
        model = InventoryItem
        fields = ('name', 'quantity', 'category', 'price')


class SoldOutItemForm(forms.ModelForm):
    item = forms.ModelChoiceField(queryset=InventoryItem.objects.all(), initial=0)

    class Meta:
        model = SoldOutItems
        fields = ['item', 'quantity_sold']

