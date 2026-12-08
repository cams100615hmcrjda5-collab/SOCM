from django.urls import path
from . import views

urlpatterns = [
    path('', views.bienvenida, name='bienvenida'),
    path('login/', views.login_view, name='login'),
    path('registro/', views.registro_view, name='registro'),
    path('logout/', views.logout_view, name='logout'),
    path('panel/alumno/', views.panel_alumno, name='panel_alumno'),
    path('panel/docente/', views.panel_docente, name='panel_docente'),
    path('panel/admin/', views.panel_admin, name='panel_admin'),
]