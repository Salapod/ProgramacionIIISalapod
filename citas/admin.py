from django.contrib import admin
from .models import Mascota, Servicio, Cita

@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'especie', 'raza', 'dueno')
    search_fields = ('nombre', 'dueno__username')

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ('mascota', 'servicio', 'fecha', 'hora', 'estado')
    list_filter = ('estado', 'fecha')
    search_fields = ('mascota__nombre', 'mascota__dueno__username')
