from django.contrib import admin
from .models import Usuario, Docentes, Estudiantes, Calificaciones, Asistencia, Bitacora, Reportes, Materias, Grupo
# Register your models here.
admin.site.register(Usuario)
admin.site.register(Docentes)
admin.site.register(Estudiantes)
admin.site.register(Calificaciones)
admin.site.register(Asistencia)
admin.site.register(Bitacora)
admin.site.register(Reportes)
admin.site.register(Materias)
admin.site.register(Grupo)