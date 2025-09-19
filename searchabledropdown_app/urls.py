from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('farmer-autocomplete/', views.farmer_autocomplete, name='farmer_autocomplete'),
]