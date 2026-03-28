from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Medico, Paciente
from .forms import MedicoForm, PacienteForm

# ==================== VISTAS PÚBLICAS ====================
def home(request):
    """Página de inicio - redirige a login o panel"""
    if request.user.is_authenticated:
        return redirect('panel')
    return redirect('login')

# ==================== PANEL DE CONTROL ====================
@login_required
def panel(request):
    """Panel principal con resumen de datos"""
    context = {
        'total_medicos': Medico.objects.count(),
        'total_pacientes': Paciente.objects.count(),
        'medicos_activos': Medico.objects.filter(activo=True).count(),
        'pacientes_recientes': Paciente.objects.order_by('-fecha_registro')[:5],
    }
    return render(request, 'gestion/panel.html', context)

# ==================== CRUD MÉDICOS ====================
@login_required
def listar_medicos(request):
    """Listar todos los médicos con filtros"""
    medicos = Medico.objects.all()
    
    # Filtros ORM (ejemplo de filtros)
    especialidad = request.GET.get('especialidad')
    if especialidad:
        medicos = medicos.filter(especialidad__icontains=especialidad)
    
    activo = request.GET.get('activo')
    if activo in ['True', 'False']:
        medicos = medicos.filter(activo=activo == 'True')
    
    return render(request, 'gestion/medico_list.html', {'medicos': medicos})

@login_required
def crear_medico(request):
    """Crear un nuevo médico"""
    if request.method == 'POST':
        form = MedicoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Médico creado exitosamente")
            return redirect('listar_medicos')
    else:
        form = MedicoForm()
    
    return render(request, 'gestion/medico_form.html', {'form': form, 'accion': 'Crear'})

@login_required
def modificar_medico(request, id):
    """Modificar un médico existente"""
    medico = get_object_or_404(Medico, id=id)
    
    if request.method == 'POST':
        form = MedicoForm(request.POST, instance=medico)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Médico modificado exitosamente")
            return redirect('listar_medicos')
    else:
        form = MedicoForm(instance=medico)
    
    return render(request, 'gestion/medico_form.html', {'form': form, 'accion': 'Modificar'})

@login_required
def eliminar_medico(request, id):
    """Eliminar un médico"""
    medico = get_object_or_404(Medico, id=id)
    
    if request.method == 'POST':
        medico.delete()
        messages.success(request, "✅ Médico eliminado exitosamente")
        return redirect('listar_medicos')
    
    return render(request, 'gestion/medico_confirm_delete.html', {'object': medico})

# ==================== CRUD PACIENTES ====================
@login_required
def listar_pacientes(request):
    """Listar todos los pacientes con filtros"""
    pacientes = Paciente.objects.select_related('medico')
    
    # Filtros ORM
    busqueda = request.GET.get('busqueda')
    if busqueda:
        pacientes = pacientes.filter(
            Q(nombre__icontains=busqueda) |
            Q(apellido__icontains=busqueda) |
            Q(rut__icontains=busqueda)
        )
    
    medico_id = request.GET.get('medico')
    if medico_id:
        pacientes = pacientes.filter(medico_id=medico_id)
    
    return render(request, 'gestion/paciente_list.html', {'pacientes': pacientes})

@login_required
def crear_paciente(request):
    """Crear un nuevo paciente"""
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Paciente creado exitosamente")
            return redirect('listar_pacientes')
    else:
        form = PacienteForm()
    
    return render(request, 'gestion/paciente_form.html', {'form': form, 'accion': 'Crear'})

@login_required
def modificar_paciente(request, id):
    """Modificar un paciente existente"""
    paciente = get_object_or_404(Paciente, id=id)
    
    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Paciente modificado exitosamente")
            return redirect('listar_pacientes')
    else:
        form = PacienteForm(instance=paciente)
    
    return render(request, 'gestion/paciente_form.html', {'form': form, 'accion': 'Modificar'})

@login_required
def eliminar_paciente(request, id):
    """Eliminar un paciente"""
    paciente = get_object_or_404(Paciente, id=id)
    
    if request.method == 'POST':
        paciente.delete()
        messages.success(request, "✅ Paciente eliminado exitosamente")
        return redirect('listar_pacientes')
    
    return render(request, 'gestion/paciente_confirm_delete.html', {'object': paciente})

# ==================== VISTAS DE LOGIN (USANDO DJANGO AUTH) ====================
def login_view(request):
    """Vista de login personalizada"""
    if request.user.is_authenticated:
        return redirect('panel')
    return render(request, 'gestion/login.html')

def logout_view(request):
    """Vista de logout"""
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, "Sesión cerrada exitosamente")
    return redirect('login')