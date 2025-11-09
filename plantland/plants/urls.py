from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Plant CRUD
    path('plants/', views.PlantListView.as_view(), name='plants_index'),
    path('plants/new/', views.PlantCreateView.as_view(), name='plants_create'),
    path('plants/<int:pk>/', views.PlantDetailView.as_view(), name='plants_detail'),
    path('plants/<int:pk>/edit/', views.PlantUpdateView.as_view(), name='plants_update'),
    path('plants/<int:pk>/delete/', views.PlantDeleteView.as_view(), name='plants_delete'),

    # Watering nested
    path('plants/<int:plant_pk>/waterings/new/', views.watering_create, name='watering_create'),
    path('waterings/<int:pk>/edit/', views.watering_update, name='watering_update'),
    path('waterings/<int:pk>/delete/', views.watering_delete, name='watering_delete'),
]
