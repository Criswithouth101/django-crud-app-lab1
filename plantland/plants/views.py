from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Plant, Watering
from django import forms

def home(request):
    return render(request, 'plants/home.html')

class OwnerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.owner == self.request.user

class PlantListView(LoginRequiredMixin, ListView):
    model = Plant
    template_name = 'plants/plants_index.html'
    context_object_name = 'plants'
    def get_queryset(self):
        return Plant.objects.filter(owner=self.request.user).order_by('name')

class PlantDetailView(LoginRequiredMixin, OwnerRequiredMixin, DetailView):
    model = Plant
    template_name = 'plants/plants_detail.html'
    context_object_name = 'plant'

class PlantCreateView(LoginRequiredMixin, CreateView):
    model = Plant
    fields = ['name', 'species', 'description', 'last_repotted']
    template_name = 'plants/plants_form.html'
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class PlantUpdateView(LoginRequiredMixin, OwnerRequiredMixin, UpdateView):
    model = Plant
    fields = ['name', 'species', 'description', 'last_repotted']
    template_name = 'plants/plants_form.html'

class PlantDeleteView(LoginRequiredMixin, OwnerRequiredMixin, DeleteView):
    model = Plant
    success_url = reverse_lazy('plants_index')
    template_name = 'plants/plants_confirm_delete.html'

# Watering CRUD (secondary model tied to a Plant)
class WateringForm(forms.ModelForm):
    class Meta:
        model = Watering
        fields = ['date', 'amount_ml']

@login_required
def watering_create(request, plant_pk):
    plant = get_object_or_404(Plant, pk=plant_pk, owner=request.user)
    if request.method == 'POST':
        form = WateringForm(request.POST)
        if form.is_valid():
            watering = form.save(commit=False)
            watering.plant = plant
            watering.save()
            return redirect(plant.get_absolute_url())
    else:
        form = WateringForm()
    return render(request, 'plants/watering_form.html', {'form': form, 'plant': plant})

@login_required
def watering_update(request, pk):
    watering = get_object_or_404(Watering, pk=pk, plant__owner=request.user)
    if request.method == 'POST':
        form = WateringForm(request.POST, instance=watering)
        if form.is_valid():
            form.save()
            return redirect(watering.plant.get_absolute_url())
    else:
        form = WateringForm(instance=watering)
    return render(request, 'plants/watering_form.html', {'form': form, 'plant': watering.plant})

@login_required
def watering_delete(request, pk):
    watering = get_object_or_404(Watering, pk=pk, plant__owner=request.user)
    plant = watering.plant
    if request.method == 'POST':
        watering.delete()
        return redirect(plant.get_absolute_url())
    return render(request, 'plants/watering_confirm_delete.html', {'watering': watering})

