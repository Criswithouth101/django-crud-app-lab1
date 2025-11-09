from django.contrib import admin
from .models import Plant, Watering

class WateringInline(admin.TabularInline):
    model = Watering
    extra = 0

@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'owner', 'last_repotted')
    list_filter = ('owner',)
    search_fields = ('name', 'species')
    inlines = [WateringInline]

@admin.register(Watering)
class WateringAdmin(admin.ModelAdmin):
    list_display = ('plant', 'date', 'amount_ml')
    list_filter = ('date',)