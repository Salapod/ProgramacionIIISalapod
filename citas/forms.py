from django import forms
from .models import Cita, Mascota

class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = ['mascota', 'servicio', 'fecha', 'hora', 'notas']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'hora': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'mascota': forms.Select(attrs={'class': 'form-control'}),
            'servicio': forms.Select(attrs={'class': 'form-control'}),
            'notas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if user.is_staff:
            self.fields['mascota'].queryset = Mascota.objects.all()
        else:
            self.fields['mascota'].queryset = user.mascota_set.all()

class AtencionCitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = ['estado', 'peso', 'sintomas', 'diagnostico', 'tratamiento', 'notas']
        widgets = {
            'sintomas': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'diagnostico': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'tratamiento': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'notas': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'peso': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
        }
