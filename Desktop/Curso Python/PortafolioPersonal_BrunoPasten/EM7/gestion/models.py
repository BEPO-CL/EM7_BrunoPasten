from django.db import models
from django.contrib.auth.models import User

class Medico(models.Model):
    """Modelo para médicos de la clínica"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    rut = models.CharField(max_length=12, unique=True, verbose_name="RUT")
    especialidad = models.CharField(max_length=100, verbose_name="Especialidad")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha creación")
    
    def __str__(self):
        return f"Dr. {self.nombre} {self.apellido} - {self.especialidad}"
    
    class Meta:
        verbose_name = "Médico"
        verbose_name_plural = "Médicos"
        ordering = ['apellido', 'nombre']


class Paciente(models.Model):
    """Modelo para pacientes de la clínica"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    rut = models.CharField(max_length=12, unique=True, verbose_name="RUT")
    edad = models.IntegerField(verbose_name="Edad")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    email = models.EmailField(verbose_name="Correo electrónico")
    direccion = models.TextField(verbose_name="Dirección", blank=True)
    medico = models.ForeignKey(
        Medico,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Médico tratante",
        related_name="pacientes"
    )
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha registro")
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.rut}"
    
    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"
        ordering = ['apellido', 'nombre']