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
        return self.usuario

class Calificaciones(models.Model):
    estudiante = models.ForeignKey(Estudiantes, on_delete=models.CASCADE)
    materia = models.CharField(max_length=100)
    nota = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.estudiante.usuario.nombre} - {self.materia}"
   
class Asistencia(models.Model):
    estudiante = models.ForeignKey(Estudiantes, on_delete=models.CASCADE)
    fecha = models.DateField()
    presente = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.estudiante.usuario.nombre} - {self.fecha} - {'Presente' if self.presente else 'Ausente'}"
   
class Bitacora(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    accion = models.CharField(max_length=255)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.nombre} - {self.accion} - {self.fecha}"

class Reportes(models.Model):
    titulo = models.CharField(max_length=255)
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
   
class Materias(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre
   
class Grupo(models.Model):
    nombre = models.CharField(max_length=100)
    estudiantes = models.ManyToManyField(Estudiantes)

    def __str__(self):
        return self.nombre
    