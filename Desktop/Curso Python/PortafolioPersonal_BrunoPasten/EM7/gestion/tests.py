from django.test import TestCase
from django.contrib.auth.models import User
from .models import Medico, Paciente

class MedicoModelTest(TestCase):
    """Pruebas para el modelo Médico"""
    
    def setUp(self):
        """Configuración inicial para las pruebas"""
        self.medico = Medico.objects.create(
            nombre="Juan",
            apellido="Pérez",
            rut="12345678-9",
            especialidad="Cardiología",
            telefono="+56912345678",
            email="juan.perez@clinica.com",
            activo=True
        )
    
    def test_str_representation(self):
        """Prueba 1: Verificar que __str__ funciona correctamente"""
        self.assertEqual(str(self.medico), "Dr. Juan Pérez - Cardiología")
    
    def test_medico_creacion(self):
        """Prueba 2: Verificar que el médico se crea correctamente"""
        self.assertEqual(self.medico.nombre, "Juan")
        self.assertEqual(self.medico.apellido, "Pérez")
        self.assertEqual(self.medico.rut, "12345678-9")
        self.assertEqual(self.medico.especialidad, "Cardiología")
    
    def test_medico_email_unico(self):
        """Prueba 3: Verificar que el email es único"""
        with self.assertRaises(Exception):
            Medico.objects.create(
                nombre="Carlos",
                apellido="López",
                rut="98765432-1",
                especialidad="Dermatología",
                telefono="+56987654321",
                email="juan.perez@clinica.com",  # Email duplicado
                activo=True
            )

class PacienteModelTest(TestCase):
    """Pruebas para el modelo Paciente"""
    
    def setUp(self):
        """Configuración inicial para las pruebas"""
        self.medico = Medico.objects.create(
            nombre="Ana",
            apellido="Gómez",
            rut="11111111-1",
            especialidad="Pediatría",
            telefono="+56911111111",
            email="ana.gomez@clinica.com",
            activo=True
        )
        
        self.paciente = Paciente.objects.create(
            nombre="María",
            apellido="Rodríguez",
            rut="22222222-2",
            edad=25,
            telefono="+56922222222",
            email="maria.rodriguez@email.com",
            direccion="Av. Principal 123",
            medico=self.medico
        )
    
    def test_str_representation(self):
        """Prueba 1: Verificar que __str__ funciona correctamente"""
        self.assertEqual(str(self.paciente), "María Rodríguez - 22222222-2")
    
    def test_paciente_creacion(self):
        """Prueba 2: Verificar que el paciente se crea correctamente"""
        self.assertEqual(self.paciente.nombre, "María")
        self.assertEqual(self.paciente.apellido, "Rodríguez")
        self.assertEqual(self.paciente.rut, "22222222-2")
        self.assertEqual(self.paciente.edad, 25)
        self.assertEqual(self.paciente.medico, self.medico)
    
    def test_paciente_sin_medico(self):
        """Prueba 3: Verificar que un paciente puede existir sin médico"""
        paciente_sin_medico = Paciente.objects.create(
            nombre="Luis",
            apellido="Torres",
            rut="33333333-3",
            edad=30,
            telefono="+56933333333",
            email="luis.torres@email.com",
            direccion="Calle Secundaria 456"
        )
        self.assertIsNone(paciente_sin_medico.medico)
    
    def test_filtro_por_medico(self):
        """Prueba 4: Verificar que se pueden filtrar pacientes por médico"""
        pacientes_del_medico = Paciente.objects.filter(medico=self.medico)
        self.assertEqual(pacientes_del_medico.count(), 1)
        self.assertEqual(pacientes_del_medico.first(), self.paciente)