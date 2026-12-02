from django.contrib.auth.decorators import login_required
from django.shortcuts import render
# Create your views here.
<<<<<<< HEAD 
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .forms import RegistroUsuarioForm
class RegistroView(CreateView):
    form_class = RegistroUsuarioForm
    template_name = 'registration/registro.html'
    success_url = reverse_lazy('login')

@login_required
def solo_para_usuarios(request):
    return render(request, 'protegido.html')
=======
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Estudiantes

class EstudianteListView(ListView):
    model = Estudiantes
    template_name = 'escuela/estudiante_lista.html'
    context_object_name = 'estudiantes'
class EstudianteCreateView(CreateView):
    model = Estudiantes
    fields = ['usuario', 'grado']
    template_name = 'escuela/estudiante_form.html'
    success_url = reverse_lazy('estudiante_lista')
class EstudianteUpdateView(UpdateView):
    model = Estudiantes
    fields = ['usuario', 'grado']
    template_name = 'escuela/estudiante_form.html'
    success_url = reverse_lazy('estudiante_lista')
class EstudianteDeleteView(DeleteView):
    model = Estudiantes
    template_name = 'escuela/estudiante_confirm_delete.html'
    success_url = reverse_lazy('estudiante_lista')
>>>>>>> 1f53ca2d48d7e38e9aba35225834ce4cd0b4727a
