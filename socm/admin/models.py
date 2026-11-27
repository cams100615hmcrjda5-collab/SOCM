from django.db import models

# Create your models here.
class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

class Docentes(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.usuario.nombre} - {self.especialidad}"

class Estudiantes(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    grado = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.usuario.nombre} - {self.grado}"
    