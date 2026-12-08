from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count, Q
from .forms import RegistroForm, LoginCorreoForm
from .models import Perfil, AsignacionAlumno, Reporte, Calificacion, Asistencia


def bienvenida(request):
    return render(request, 'home.html')


def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre_completo']
            correo = form.cleaned_data['correo'].lower()
            rol = form.cleaned_data['rol']
            password = form.cleaned_data['password']

            user = User.objects.create_user(
                username=correo,
                email=correo,
                password=password,
                first_name=nombre
            )
            perfil, created = Perfil.objects.get_or_create(
                user=user,
                defaults={'rol': rol}
            )
            if not created:
                perfil.rol = rol
                perfil.save()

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
    mis_reportes = Reporte.objects.filter(alumno=request.user).select_related('docente').order_by('-fecha')
    mis_calificaciones = Calificacion.objects.filter(alumno=request.user).select_related('docente').order_by('-fecha')
    mis_asistencias = Asistencia.objects.filter(alumno=request.user)

    promedio_alumno = None
    if mis_calificaciones.exists():
        promedio_alumno = round(
            sum(float(c.puntaje) for c in mis_calificaciones) / mis_calificaciones.count(),
            2
        )

    porcentaje_asistencia = 100
    total_asistencias = mis_asistencias.count()
    if total_asistencias > 0:
        validas = mis_asistencias.filter(estado__in=['presente', 'justificado']).count()
        porcentaje_asistencia = round((validas / total_asistencias) * 100, 1)

    context = {
        'mis_reportes': mis_reportes,
        'mis_calificaciones': mis_calificaciones,
        'promedio_alumno': promedio_alumno,
        'porcentaje_asistencia': porcentaje_asistencia,
    }
    return render(request, 'paneles/alumnos.html', context)


@login_required
def panel_docente(request):
    asignaciones = AsignacionAlumno.objects.filter(docente=request.user).select_related('alumno', 'alumno__perfil')

    if request.method == 'POST':
        alumno_id = request.POST.get('alumno_id')
        asignacion_valida = asignaciones.filter(alumno_id=alumno_id).first()

        if not asignacion_valida:
            messages.error(request, "Solo puedes registrar datos para tus alumnos asignados.")
            return redirect('panel_docente')

        # Si el formulario envía calificación (puntaje)
        if 'puntaje' in request.POST:
            parcial = request.POST.get('parcial', 'Parcial 1').strip() or 'Parcial 1'
            puntaje_texto = request.POST.get('puntaje', '').strip()
            observaciones = request.POST.get('observaciones', '').strip()

            try:
                puntaje = float(puntaje_texto)
                if puntaje < 0 or puntaje > 10:
                    messages.error(request, "La calificación debe estar entre 0 y 10.")
                else:
                    Calificacion.objects.create(
                        docente=request.user,
                        alumno=asignacion_valida.alumno,
                        materia=asignacion_valida.materia,
                        parcial=parcial,
                        puntaje=puntaje,
                        observaciones=observaciones
                    )
                    messages.success(request, "Calificación guardada correctamente.")
                    return redirect('panel_docente')
            except ValueError:
                messages.error(request, "Ingresa un número válido para la calificación.")

        # Si el formulario envía reporte
        else:
            tipo = request.POST.get('tipo', 'conducta')
            motivo = request.POST.get('motivo', '').strip()
            descripcion = request.POST.get('descripcion', '').strip()

            if not motivo:
                messages.error(request, "El motivo del reporte es obligatorio.")
            else:
                Reporte.objects.create(
                    alumno=asignacion_valida.alumno,
                    docente=request.user,
                    tipo=tipo,
                    motivo=motivo,
                    descripcion=descripcion
                )
                messages.success(request, "Reporte registrado correctamente.")
                return redirect('panel_docente')

    calificaciones_docente = Calificacion.objects.filter(docente=request.user).select_related('alumno').order_by('-fecha')
    mis_reportes = Reporte.objects.filter(docente=request.user).select_related('alumno').order_by('-fecha')

    promedio_general = None
    if calificaciones_docente.exists():
        promedio_general = round(
            sum(float(c.puntaje) for c in calificaciones_docente) / calificaciones_docente.count(),
            2
        )

    context = {
        'asignaciones': asignaciones,
        'cantidad_alumnos': asignaciones.count(),
        'calificaciones_docente': calificaciones_docente,
        'promedio_general': promedio_general,
        'mis_reportes': mis_reportes,
    }
    return render(request, 'paneles/docentes.html', context)


@login_required
def panel_asistencia(request):
    asignaciones = AsignacionAlumno.objects.filter(
        docente=request.user
    ).select_related('alumno', 'alumno__perfil')

    fecha_str = request.GET.get('fecha') or request.POST.get('fecha')
    try:
        fecha_seleccionada = timezone.datetime.strptime(fecha_str, '%Y-%m-%d').date() if fecha_str else timezone.localdate()
    except ValueError:
        fecha_seleccionada = timezone.localdate()

    if request.method == 'POST':
        guardados = 0
        for asignacion in asignaciones:
            estado = request.POST.get(f'estado_{asignacion.id}')
            obs = request.POST.get(f'obs_{asignacion.id}', '').strip()

            if estado in ['presente', 'falta', 'retardo', 'justificado']:
                Asistencia.objects.update_or_create(
                    docente=request.user,
                    alumno=asignacion.alumno,
                    materia=asignacion.materia,
                    fecha=fecha_seleccionada,
                    defaults={
                        'estado': estado,
                        'observaciones': obs
                    }
                )
                guardados += 1

        if guardados > 0:
            messages.success(request, f"Asistencia del {fecha_seleccionada.strftime('%d/%m/%Y')} guardada correctamente.")
        return redirect(f"{request.path}?fecha={fecha_seleccionada}")

    registros_fecha = Asistencia.objects.filter(
        docente=request.user,
        fecha=fecha_seleccionada
    )
    mapa_asistencias = {
        (r.alumno_id, r.materia): r for r in registros_fecha
    }

    for asignacion in asignaciones:
        reg = mapa_asistencias.get((asignacion.alumno_id, asignacion.materia))
        asignacion.estado_actual = reg.estado if reg else 'presente'
        asignacion.obs_actual = reg.observaciones if reg else ''

    return render(request, 'paneles/asistencia.html', {
        'asignaciones': asignaciones,
        'cantidad_alumnos': asignaciones.count(),
        'fecha_seleccionada': fecha_seleccionada,
        'ya_registrada': registros_fecha.exists(),
    })


@login_required
def panel_bitacora(request):
    asignaciones = AsignacionAlumno.objects.filter(docente=request.user).select_related('alumno', 'alumno__perfil')

    if request.method == 'POST':
        alumno_id = request.POST.get('alumno_id')
        tipo = request.POST.get('tipo', 'conducta')
        motivo = request.POST.get('motivo', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()

        asignacion_valida = asignaciones.filter(alumno_id=alumno_id).first()
        if not asignacion_valida:
            messages.error(request, "Solo puedes crear reportes para tus alumnos asignados.")
        elif not motivo:
            messages.error(request, "El motivo del reporte es obligatorio.")
        else:
            Reporte.objects.create(
                alumno=asignacion_valida.alumno,
                docente=request.user,
                tipo=tipo,
                motivo=motivo,
                descripcion=descripcion
            )
            messages.success(request, "Reporte registrado correctamente.")
            return redirect('panel_bitacora')

    mis_reportes = Reporte.objects.filter(docente=request.user).select_related('alumno').order_by('-fecha')
    return render(request, 'paneles/bitacora.html', {
        'asignaciones': asignaciones,
        'cantidad_alumnos': asignaciones.count(),
        'mis_reportes': mis_reportes,
    })


@login_required
def panel_admin(request):
    todos_los_reportes = Reporte.objects.select_related('alumno', 'docente').order_by('-fecha')
    total_alumnos = User.objects.filter(perfil__rol='alumno').count()
    context = {
        'todos_los_reportes': todos_los_reportes,
        'total_reportes': todos_los_reportes.count(),
        'total_alumnos': total_alumnos,
    }
    return render(request, 'paneles/administrador.html', context)


@login_required
def panel_alertas(request):
    todos_los_reportes = Reporte.objects.select_related('alumno', 'docente').order_by('-fecha')
    return render(request, 'paneles/alertas.html', {
        'todos_los_reportes': todos_los_reportes,
        'total_reportes': todos_los_reportes.count(),
    })


@login_required
def panel_gestion(request):
    docentes = User.objects.filter(perfil__rol='docente').select_related('perfil')
    alumnos = User.objects.filter(perfil__rol='alumno').select_related('perfil')
    asignaciones = AsignacionAlumno.objects.select_related('docente', 'alumno').all()

    if request.method == 'POST':
        docente_id = request.POST.get('docente_id')
        alumno_id = request.POST.get('alumno_id')
        materia = request.POST.get('materia', 'General').strip() or 'General'
        if docente_id and alumno_id:
            asignacion, created = AsignacionAlumno.objects.get_or_create(
                docente_id=docente_id,
                alumno_id=alumno_id,
                defaults={'materia': materia}
            )
            if not created and asignacion.materia != materia:
                asignacion.materia = materia
                asignacion.save()
                messages.success(request, "Asignación actualizada correctamente.")
            elif created:
                messages.success(request, "Alumno asignado al docente correctamente.")
            else:
                messages.info(request, "Ese alumno ya estaba asignado a este docente.")
            return redirect('panel_gestion')

    context = {
        'docentes': docentes,
        'alumnos': alumnos,
        'asignaciones': asignaciones,
    }
    return render(request, 'paneles/gestion.html', context)


@login_required
def asistencias_alumnos(request):
    mis_asistencias = Asistencia.objects.filter(
        alumno=request.user
    ).select_related('docente').order_by('-fecha')

    mis_reportes = Reporte.objects.filter(
        alumno=request.user,
        tipo='asistencia'
    ).select_related('docente').order_by('-fecha')

    stats = mis_asistencias.aggregate(
        total=Count('id'),
        presentes=Count('id', filter=Q(estado='presente')),
        faltas=Count('id', filter=Q(estado='falta')),
        retardos=Count('id', filter=Q(estado='retardo')),
        justificados=Count('id', filter=Q(estado='justificado')),
    )

    porcentaje_asistencia = 100
    if stats['total'] > 0:
        validas = stats['presentes'] + stats['justificados']
        porcentaje_asistencia = round((validas / stats['total']) * 100, 1)

    return render(request, 'paneles/asistencias_alumnos.html', {
        'mis_asistencias': mis_asistencias,
        'mis_reportes': mis_reportes,
        'stats': stats,
        'porcentaje_asistencia': porcentaje_asistencia,
    })


@login_required
def panel_reportes(request):
    rol = getattr(getattr(request.user, 'perfil', None), 'rol', 'alumno')
    if rol == 'admin':
        reportes = Reporte.objects.select_related('alumno', 'docente').order_by('-fecha')
    else:
        reportes = Reporte.objects.filter(alumno=request.user).select_related('docente').order_by('-fecha')

    return render(request, 'paneles/reportes.html', {
        'mis_reportes': reportes,
        'todos_los_reportes': reportes,
    })