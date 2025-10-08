from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import UsuarioPersonalizado    
from django.contrib.auth import get_user_model

User= get_user_model()

class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)
    avatar = forms.ImageField(required=False, initial='avatars/default.svg', widget=forms.ClearableFileInput(attrs={"class": "form-control"}))

    class Meta:
        model = UsuarioPersonalizado
        fields = ("username", "email", "password1", "password2", "avatar")   

class LoginUsuarioForm(AuthenticationForm):
    username = forms.CharField(label="Nombre de usuario")
    password = forms.CharField(label="Contraseña", widget=forms.PasswordInput)


class EditarPerfilForm(forms.ModelForm):
    avatar = forms.ImageField(required=False, initial='avatars/default.svg', widget=forms.ClearableFileInput(attrs={"class": "form-control"}))
    class Meta:
        model = UsuarioPersonalizado
        fields = ("email", "first_name", "last_name", "avatar", "bio")
        widgets = {
            "email" : forms.EmailInput(attrs={"class": "form-control"}),
            "first_name" : forms.TextInput(attrs={"class": "form-control"}),
            "last_name" : forms.TextInput(attrs={"class": "form-control"}),
            "bio" : forms.TextInput(attrs={"class": "form-control", "rows": 3}),
        }