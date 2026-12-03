from django.contrib.auth.decorators import login_required
from django.shortcuts import render
# Create your views here.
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

def home(request):
    return render(request, 'home.html')

def login_view(request):
    return render(request, 'registration/login.html')

def logout_view(request):
    return render(request, 'registration/logout.html')

def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'registration/registro_exitoso.html')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'registration/registro.html', {'form': form})

def protegido(request):
    return render(request, 'protegido.html')
