from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # <-- Agrega esta línea para home.html
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro, name='registro'),
    path('protegido/', views.protegido, name='protegido'),
]