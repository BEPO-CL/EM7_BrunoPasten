from django.contrib import admin
from .models import Medico, Paciente

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'rut', 'especialidad', 'activo')
    search_fields = ('nombre', 'apellido', 'rut')
    list_filter = ('especialidad', 'activo')
    list_editable = ('activo',)

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'rut', 'edad', 'medico')
    search_fields = ('nombre', 'apellido', 'rut')
    list_filter = ('medico',)