from django.urls import path
from . import views

urlpatterns = [
    # Públicas
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Panel
    path('panel/', views.panel, name='panel'),
    
    # CRUD Médicos
    path('medicos/', views.listar_medicos, name='listar_medicos'),
    path('medicos/crear/', views.crear_medico, name='crear_medico'),
    path('medicos/modificar/<int:id>/', views.modificar_medico, name='modificar_medico'),
    path('medicos/eliminar/<int:id>/', views.eliminar_medico, name='eliminar_medico'),
    
    # CRUD Pacientes
    path('pacientes/', views.listar_pacientes, name='listar_pacientes'),
    path('pacientes/crear/', views.crear_paciente, name='crear_paciente'),
    path('pacientes/modificar/<int:id>/', views.modificar_paciente, name='modificar_paciente'),
    path('pacientes/eliminar/<int:id>/', views.eliminar_paciente, name='eliminar_paciente'),
]