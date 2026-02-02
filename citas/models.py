from django.db import models
from django.contrib.auth.models import User

class Mascota(models.Model):
    ESPECIE_CHOICES = [
        ('Perro', 'Perro'),
        ('Gato', 'Gato'),
        ('Ave', 'Ave'),
        ('Conejo', 'Conejo'),
        ('Hamster', 'Hamster'),
        ('Reptil', 'Reptil'),
        ('Otro', 'Otro'),
    ]
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIE_CHOICES)
    raza = models.CharField(max_length=100, blank=True)
    edad = models.IntegerField()
    dueno = models.ForeignKey(User, on_delete=models.CASCADE)
    foto = models.ImageField(upload_to='mascotas/', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.dueno.username})"

class Servicio(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre

class Cita(models.Model):
    ESTADO_CHOICES = [
        ('Pendiente', 'Pendiente'),
        ('Confirmada', 'Confirmada'),
        ('Completada', 'Completada'),
        ('Cancelada', 'Cancelada'),
    ]
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='Pendiente')
    notas = models.TextField(blank=True)
    
    # Historial Médico
    peso = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="Peso en kg")
    sintomas = models.TextField(blank=True, help_text="Descripción de síntomas")
    diagnostico = models.TextField(blank=True, help_text="Diagnóstico veterinario")
    tratamiento = models.TextField(blank=True, help_text="Tratamiento recetado")

    def __str__(self):
        return f"Cita para {self.mascota} - {self.fecha} {self.hora}"
