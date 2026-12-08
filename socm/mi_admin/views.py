from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroForm, LoginCorreoForm
from .models import Perfil

def bienvenida(request):
    return render(request, 'home.html')

def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre_completo']
            correo = form.cleaned_data['correo']
            rol = form.cleaned_data['rol']
            password = form.cleaned_data['password']

            user = User.objects.create_user(
                username=correo,
                email=correo,
                password=password,
                first_name=nombre
            )
            Perfil.objects.create(user=user, rol=rol)
            messages.success(request, "Cuenta creada correctamente. Ahora inicia sesión.")
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registration/registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginCorreoForm(request.POST)
        if form.is_valid():
            correo = form.cleaned_data['correo'].lower()
            password = form.cleaned_data['password']

            try:
                user_obj = User.objects.get(email=correo)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None

            if user is not None:
                login(request, user)
                rol = getattr(getattr(user, 'perfil', None), 'rol', 'alumno')
                if rol == 'admin':
                    return redirect('panel_admin')
                elif rol == 'docente':
                    return redirect('panel_docente')
                return redirect('panel_alumno')
            else:
                messages.error(request, "Correo o contraseña incorrectos.")
    else:
        form = LoginCorreoForm()
    return render(request, 'registration/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('bienvenida')

@login_required
def panel_alumno(request):
    return render(request, 'paneles/alumnos.html')

@login_required
def panel_docente(request):
    return render(request, 'paneles/docentes.html')
@login_required
def panel_asistencia(request):
    return render(request, 'paneles/asistencia.html')
@login_required
def panel_bitacora(request):
    return render(request, 'paneles/bitacora.html')

@login_required
def panel_admin(request):
    return render(request, 'paneles/administrador.html')
@login_required
def panel_alertas(request):
    return render(request, 'paneles/alertas.html')

@login_required
def panel_gestion(request):
    return render(request, 'paneles/gestion.html')
@login_required
def asistencias_alumnos(request):
    return render(request, 'paneles/asistencias_alumnos.html')
@login_required
def panel_reportes(request):
    return render(request, 'paneles/reportes.html')
