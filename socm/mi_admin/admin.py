from django.contrib import admin
from .models import Perfil, AsignacionAlumno, Reporte
from .models import Perfil, AsignacionAlumno, Reporte, Calificacion, Asistencia

admin.site.register(Asistencia)


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('user', 'rol', 'grupo', 'matricula')
    list_filter = ('rol', 'grupo')


@admin.register(AsignacionAlumno)
class AsignacionAlumnoAdmin(admin.ModelAdmin):
    list_display = ('docente', 'alumno', 'materia')
    list_filter = ('materia',)


@admin.register(Reporte)
class ReporteAdmin(admin.ModelAdmin):
    list_display = ('id', 'alumno', 'docente', 'tipo', 'motivo', 'fecha', 'atendido')
    list_filter = ('tipo', 'atendido')