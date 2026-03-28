from django import forms
from .models import Medico, Paciente

class MedicoForm(forms.ModelForm):
    """Formulario para médicos"""
    class Meta:
        model = Medico
        fields = ['nombre', 'apellido', 'rut', 'especialidad', 'telefono', 'email', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Juan'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Pérez'}),
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 12345678-9'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Cardiología'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: +56912345678'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class PacienteForm(forms.ModelForm):
    """Formulario para pacientes"""
    class Meta:
        model = Paciente
        fields = ['nombre', 'apellido', 'rut', 'edad', 'telefono', 'email', 'direccion', 'medico']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: María'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: González'}),
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 98765432-1'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 30'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: +56987654321'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'paciente@ejemplo.com'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Dirección completa'}),
            'medico': forms.Select(attrs={'class': 'form-control'}),
        }