from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

#  Singupform
class RegistrationForm(UserCreationForm):
    email = forms.EmailField(max_length=255, required=True)
    mobile = forms.CharField(max_length=20, required=True)
    country = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User # User Model
        fields = ['username',  'email', 'password1', 'password2',]