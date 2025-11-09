from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Plant(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    last_repotted = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='plants')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('plants_detail', kwargs={'pk': self.pk})

class Watering(models.Model):
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name='waterings')
    date = models.DateField()
    amount_ml = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.amount_ml} ml on {self.date}"
