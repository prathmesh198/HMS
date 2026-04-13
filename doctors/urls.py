from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('<int:doctor_id>/', views.doctor_profile, name='doctor_profile'),
]