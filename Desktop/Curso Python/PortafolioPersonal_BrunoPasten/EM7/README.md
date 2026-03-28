# Clínica Salud - Evaluación Modular 7

Sistema de gestión de pacientes y médicos desarrollado con Django.

## Requisitos

- Python 3.8+
- Django 6.0.3
- PostgreSQL

## 📋 Descripción

Aplicación web que permite gestionar de forma completa los registros de médicos y pacientes de una clínica. Implementa operaciones CRUD (Crear, Leer, Actualizar, Eliminar), filtros de búsqueda, autenticación de usuarios y pruebas unitarias.

### Características principales

| Módulo | Funcionalidades |
|--------|-----------------|
| **Médicos** | Crear, listar, modificar, eliminar, filtrar por especialidad y estado |
| **Pacientes** | Crear, listar, modificar, eliminar, buscar por nombre o RUT, asignar médico tratante |
| **Autenticación** | Login/Logout, protección de vistas con `@login_required` |
| **Panel Admin** | Interfaz administrativa con filtros y búsquedas personalizadas |
| **Pruebas** | Tests unitarios para ambos modelos (3+ validaciones cada uno) |

## 🚀 Tecnologías utilizadas

| Tecnología   | Versión | Uso                 |
|--------------|---------|---------------------|
| Python       | 3.10+   | Lenguaje base       |
| Django       | 6.0.3   | Framework web       |
| PostgreSQL   | 15+     | Base de datos       |
| Bootstrap    | 5.3     | Interfaz responsiva |
| Font Awesome | 6.0     | Iconos              |

## 📁 Estructura del proyecto
EM7_BrunoPasten/
├── clinica_project/ # Configuración del proyecto
│ ├── settings.py # Configuración (BD, apps, estáticos)
│ ├── urls.py # URLs principales
│ └── wsgi.py # Punto de entrada WSGI
├── gestion/ # Aplicación principal
│ ├── migrations/ # Migraciones de base de datos
│ ├── templates/gestion/ # Plantillas HTML
│ │ ├── base.html # Plantilla base (Bootstrap)
│ │ ├── login.html # Página de login
│ │ ├── panel.html # Panel de control
│ │ ├── medico_list.html # Listado de médicos
│ │ ├── medico_form.html # Formulario médicos
│ │ ├── paciente_list.html # Listado de pacientes
│ │ ├── paciente_form.html # Formulario pacientes
│ │ └── *_confirm_delete.html # Confirmación eliminación
│ ├── static/css/ # Archivos estáticos
│ │ └── styles.css # Estilos personalizados
│ ├── models.py # Modelos (Medico, Paciente)
│ ├── views.py # Vistas (CRUD + lógica)
│ ├── forms.py # Formularios (ModelForm)
│ ├── admin.py # Configuración panel admin
│ ├── urls.py # URLs de la app
│ └── tests.py # Pruebas unitarias
├── static/ # Archivos estáticos globales
├── .gitignore # Archivos excluidos del repo
├── manage.py # Script de administración
└── README.md # Este archivo


## 🔧 Instalación y configuración

### Requisitos previos

- Python 3.10 o superior
- PostgreSQL 15 o superior
- pip (gestor de paquetes de Python)
- Git

### Pasos para ejecutar localmente

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/BEPO-CL/EM7_BrunoPasten.git
   cd EM7_BrunoPasten
2. **Crear y activar entorno virtual**
a. En Windows:
python -m venv venv
venv\Scripts\activate
b. En Linux/Mac
python3 -m venv venv
source venv/bin/activate
3.  **Instalar dependencias**
pip install django psycopg2-binary
4. **Configurar PostgreSQL**
Abre pgAdmin y crea una base de datos llamada clinica_db
Actualiza las credenciales en clinica_project/settings.py:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'clinica_db',
        'USER': 'postgres',
        'PASSWORD': '123456',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
5. **Ejecutar migraciones**
python manage.py makemigrations
python manage.py migrate
6. **Crear superusuario**
python manage.py createsuperuserU
Usuario: admin
Email: admin@clinica.com
Contraseña: admin1234
7. **Ejecutar pruebas**
python manage.py test gestion
8. **Iniciar servidor**
python manage.py runserver
9. **Acceder a la aplicacion**
Página principal: http://127.0.0.1:8000/
Panel admin: http://127.0.0.1:8000/admin/
Credenciales de prueba: admin / admin1234

## 🔍 Consultas ORM implementadas
| Funcionalidad	                       | Código ORM
|--------------------------------------|-----------------------------------------|
| Filtrar médicos por especialidad     |Medico.objects.filter(especialidad__icontains=valor)
| Buscar pacientes por nombre/RUT      |Paciente.objects.filter(Q (nombre__icontains=busqueda) | Q(rut__icontains=busqueda))
| Listar pacientes con médico asignado |Paciente.objects.select_related('medico')
| Contar médicos activos               |Medico.objects.filter(activo=True).count()

## 🧪 Pruebas unitarias
|Modelo Medico (4 pruebas)|
test_str_representation: Verifica la representación en string
test_medico_creacion: Valida creación correcta
test_medico_email_unico: Asegura unicidad del email
test_medico_activo_por_defecto: Valida campo activo

|Modelo Paciente (4 pruebas)|
test_str_representation: Verifica la representación en string
test_paciente_creacion: Valida creación correcta
test_paciente_sin_medico: Permite pacientes sin médico asignado
test_filtro_por_medico: Verifica filtrado por médico tratante

## 🛡️ Seguridad
✅ Tokens CSRF en todos los formularios ({% csrf_token %})
✅ Vistas protegidas con @login_required
✅ Uso de get_object_or_404() para evitar errores
✅ Password hashing automático de Django
✅ Validación de formularios con form.is_valid()

## 👤 Autor
Bruno Pastén
GitHub: @BEPO-CL

## 📄 Licencia
Este proyecto fue desarrollado con fines educativos como parte del curso IT Academy - Desarrollo de Aplicaciones Full Stack Python Trainee.

*Evaluación Modular 7 - Sistema de Gestión de Clínica Salud*
Fecha: Marzo 2026