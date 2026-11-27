from django.shortcuts import render
# Create your views here.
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
