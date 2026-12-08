from django.urls import path
from . import views

urlpatterns = [
    path('', views.bienvenida, name='bienvenida'),
    path('login/', views.login_view, name='login'),
    path('registro/', views.registro_view, name='registro'),
    path('logout/', views.logout_view, name='logout'),
    path('panel/alumno/', views.panel_alumno, name='panel_alumno'),
    path('panel/docente/', views.panel_docente, name='panel_docente'),
    path('panel/asistencia/', views.panel_asistencia, name='panel_asistencia'),
    path('panel/bitacora/', views.panel_bitacora, name='panel_bitacora'),
    path('panel/admin/', views.panel_admin, name='panel_admin'),
    path('panel/alertas/', views.panel_alertas, name='panel_alertas'),
    path('panel/gestion/', views.panel_gestion, name='panel_gestion'),
    path('panel/asistencias_alumnos/', views.asistencias_alumnos, name='asistencias_alumnos'),
    path('panel/reportes/', views.panel_reportes, name='panel_reportes'),
    
]