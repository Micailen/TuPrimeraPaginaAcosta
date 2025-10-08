from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Manicura

class RegistroManicuraForm(UserCreationForm):
    email = forms.EmailField(required=True)
    especialidad = forms.CharField(max_length=100, required=False)
    telefono = forms.CharField(max_length=20, required=False)
    bio = forms.CharField(widget=forms.Textarea, required=False)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2", "especialidad", "telefono", "bio")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            manicura = Manicura.objects.create(
                nombre=user.username,
                especialidad=self.cleaned_data.get("especialidad", ""),
                telefono=self.cleaned_data.get("telefono", ""),
                email=user.email,
                bio=self.cleaned_data.get("bio", "")
            )
        return user
