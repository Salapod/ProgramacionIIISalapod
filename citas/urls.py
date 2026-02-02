from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('mis-citas/', views.ListaCitas.as_view(), name='lista_citas'),
    path('citas/<int:pk>/atender/', views.AtenderCita.as_view(), name='atender_cita'),
    path('agendar/', views.NuevaCita.as_view(), name='nueva_cita'),
    path('registrar-mascota/', views.RegistroMascota.as_view(), name='registrar_mascota'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
]
