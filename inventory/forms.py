from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password


class inventory_reg(forms.ModelForm):
    First_name = forms.CharField(max_length=100)
    Last_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    Password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))
    Confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'}))

    class Meta:
        model = User
        fields = ['First_name', 'Last_name', 'email', 'Password', 'Confirm_password']

    def clean(self):
        clean_data = super().clean()
        password = clean_data.get("Password")
        email = clean_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists.")
        if email:
            clean_data['username'] = email
        confirm_password = clean_data.get("Confirm_password")
        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return clean_data
    
    def save(self,commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        user.set_password(self.cleaned_data['Password'])
        if commit:
            user.save()
        return user


class EmailLoginForm(AuthenticationForm):
    username = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}))