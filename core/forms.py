from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        
    username = forms.CharField(widget=forms.TextInput(attrs={"class": "w-full py-4 px-6 rounded-xl border", "placeholder": "Username"}))
    email = forms.CharField(widget=forms.EmailInput(attrs={"class": "w-full py-4 px-6 rounded-xl border", "placeholder": "Email"}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "w-full py-4 px-6 rounded-xl border", "placeholder": "Password"}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "w-full py-4 px-6 rounded-xl border", "placeholder": "Confirm Password"}))

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={"class": "w-full py-4 px-6 rounded-xl border", "placeholder": "Username"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "w-full py-4 px-6 rounded-xl border", "placeholder": "Password"}))