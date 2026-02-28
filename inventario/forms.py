from django import forms
from .models import Equipo


class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = [
            'serial', 'marca', 'modelo', 'tipo',
            'usuarioAsignado', 'area', 'fechaEntrega', 'estado'
        ]
        widgets = {
            'serial': forms.TextInput(attrs={'placeholder': 'Ej: SN-001-2024'}),
            'marca': forms.TextInput(attrs={'placeholder': 'Ej: Dell, HP, Lenovo'}),
            'modelo': forms.TextInput(attrs={'placeholder': 'Ej: Latitude 5520'}),
            'tipo': forms.Select(),
            'usuarioAsignado': forms.TextInput(attrs={'placeholder': 'Nombre completo del usuario'}),
            'area': forms.TextInput(attrs={'placeholder': 'Ej: Contabilidad, Sistemas'}),
            'fechaEntrega': forms.DateInput(attrs={'type': 'date'}),
            'estado': forms.Select(attrs={'class': 'estado-select'}),
        }
        labels = {
            'serial': 'Serial',
            'marca': 'Marca',
            'modelo': 'Nombre de equipo',
            'tipo': 'Tipo de equipo',
            'usuarioAsignado': 'Usuario asignado',
            'area': 'Área',
            'fechaEntrega': 'Fecha de revisión',
            'estado': 'Estado',
        }
