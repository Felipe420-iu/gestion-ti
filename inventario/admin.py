from django.contrib import admin
from .models import Equipo


@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('serial', 'marca', 'modelo', 'tipo', 'usuarioAsignado', 'area', 'estado', 'fechaEntrega')
    list_filter = ('tipo', 'area', 'estado')
    search_fields = ('serial', 'marca', 'modelo', 'usuarioAsignado')
