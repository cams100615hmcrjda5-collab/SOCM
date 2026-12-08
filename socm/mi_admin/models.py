from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
class Perfil(models.Model):
    ROLES = (
        ('admin', 'Administrador'),
        ('docente', 'Docente'),
        ('alumno', 'Alumno'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    rol = models.CharField(max_length=20, choices=ROLES, default='alumno')
    grupo = models.CharField(max_length=20, blank=True, default='Sin grupo')
    matricula = models.CharField(max_length=20, blank=True, default='')

    def __str__(self):
        return f"{self.user.first_name or self.user.username} ({self.get_rol_display()})"


class AsignacionAlumno(models.Model):
    docente = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='alumnos_asignados',
        limit_choices_to={'perfil__rol': 'docente'}
    )
    alumno = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='docentes_asignados',
        limit_choices_to={'perfil__rol': 'alumno'}
    )
    materia = models.CharField(max_length=80, default='General')

    class Meta:
        unique_together = ('docente', 'alumno', 'materia')

    def __str__(self):
        docente_nombre = self.docente.first_name or self.docente.username
        alumno_nombre = self.alumno.first_name or self.alumno.username
        return f"{docente_nombre} -> {alumno_nombre} ({self.materia})"


class Reporte(models.Model):
    TIPOS = (
        ('academico', 'Riesgo Académico'),
        ('asistencia', 'Asistencia / Retardos'),
        ('conducta', 'Bitácora Actitudinal'),
    )
    alumno = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reportes_recibidos')
    docente = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reportes_emitidos')
    tipo = models.CharField(max_length=20, choices=TIPOS, default='conducta')
    motivo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)
    atendido = models.BooleanField(default=False)

    def __str__(self):
        alumno_nombre = self.alumno.first_name or self.alumno.username
        return f"Reporte #{self.id} - {alumno_nombre}: {self.motivo}"
class Calificacion(models.Model):
    docente = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='calificaciones_docente'
    )
    alumno = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='calificaciones_alumno'
    )
    materia = models.CharField(max_length=120)
    parcial = models.CharField(max_length=50, default='Parcial 1')
    puntaje = models.DecimalField(max_digits=4, decimal_places=2)
    observaciones = models.TextField(blank=True, null=True)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.alumno.username} - {self.materia}: {self.puntaje}"



class Asistencia(models.Model):
    ESTADOS = (
        ('presente', 'Presente'),
        ('falta', 'Falta'),
        ('retardo', 'Retardo'),
        ('justificado', 'Justificado'),
    )
    docente = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='asistencias_docente'
    )
    alumno = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='asistencias_alumno'
    )
    materia = models.CharField(max_length=80, default='General')
    fecha = models.DateField(default=timezone.localdate)
    estado = models.CharField(max_length=15, choices=ESTADOS, default='presente')
    observaciones = models.CharField(max_length=200, blank=True, default='')

    class Meta:
        unique_together = ('docente', 'alumno', 'materia', 'fecha')
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.fecha} - {self.alumno.username} ({self.materia}): {self.get_estado_display()}"