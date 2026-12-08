from django import forms
from django.contrib.auth.models import User
from .models import Perfil

class RegistroForm(forms.Form):
    nombre_completo = forms.CharField(
        label="Nombre completo",
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'input-socm'})
    )
    correo = forms.EmailField(
        label="Correo Electrónico",
        widget=forms.EmailInput(attrs={'class': 'input-socm'})
    )
    rol = forms.ChoiceField(
        label="Tipo de cuenta",
        choices=Perfil.ROLES,
        widget=forms.Select(attrs={'class': 'input-socm'})
    )
    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={'class': 'input-socm'})
    )

    def clean_correo(self):
        correo = self.cleaned_data.get('correo').lower()
        if User.objects.filter(email=correo).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        return correo


class LoginCorreoForm(forms.Form):
    correo = forms.EmailField(
        label="Correo Electrónico",
        widget=forms.EmailInput(attrs={'class': 'input-socm'})
    )
    password = forms.CharField(
        label="Contraseña de usuario",
        widget=forms.PasswordInput(attrs={'class': 'input-socm'})
    )