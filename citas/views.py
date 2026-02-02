from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Cita, Mascota
from django.contrib.auth.forms import UserCreationForm
from .forms import CitaForm, AtencionCitaForm

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


def home(request):
    return render(request, 'home.html')

class ListaCitas(LoginRequiredMixin, ListView):
    model = Cita
    template_name = 'citas_list.html'
    context_object_name = 'citas'

    def get_queryset(self):
        queryset = Cita.objects.all().order_by('fecha', 'hora')
        if not self.request.user.is_staff:
            queryset = queryset.filter(mascota__dueno=self.request.user)
        
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(mascota__nombre__icontains=q) | 
                Q(mascota__dueno__username__icontains=q) |
                Q(servicio__nombre__icontains=q)
            )
        return queryset

class AtenderCita(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Cita
    form_class = AtencionCitaForm
    template_name = 'atender_cita.html'
    success_url = reverse_lazy('lista_citas')

    def test_func(self):
        return self.request.user.is_staff

class NuevaCita(LoginRequiredMixin, CreateView):
    model = Cita
    form_class = CitaForm
    template_name = 'cita_form.html'
    success_url = reverse_lazy('lista_citas')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

class RegistroMascota(LoginRequiredMixin, CreateView):
    model = Mascota
    fields = ['nombre', 'especie', 'raza', 'edad', 'foto']
    template_name = 'mascota_form.html'
    success_url = reverse_lazy('home')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        return form

    def form_valid(self, form):
        form.instance.dueno = self.request.user
        return super().form_valid(form)
