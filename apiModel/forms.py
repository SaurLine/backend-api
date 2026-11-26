from django import forms
from .models import Empleados
from django.core import validators

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleados
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.TextInput(attrs={'class': 'form-control'})
        }

    nombre = forms.CharField(
        max_length=100,
        validators=[
            validators.MinLengthValidator(2, message="El nombre debe tener al menos 2 caracteres")
        ]
)
    widgets = {
        'nombre': forms.TextInput(attrs={'class': 'form-control'}),
    }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if not nombre.isalpha():
            raise forms.ValidationError("El nombre solo puede contener letras")
        return nombre