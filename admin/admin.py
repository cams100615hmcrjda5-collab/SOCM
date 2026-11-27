from django.contrib import admin
from .models import Usuario, Docentes, Estudiantes
# Register your models here.
admin.site.register(Usuario)
admin.site.register(Docentes)
admin.site.register(Estudiantes)