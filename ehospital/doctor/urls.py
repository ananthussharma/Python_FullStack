from django.urls import path
from . import views

app_name = 'doctor'

urlpatterns = [
    path('register/', views.doctor_register, name='register'),
    path('login/', views.doctor_login, name='login'),
    path('logout/', views.doctor_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('patients/', views.patient_list, name='patients'),
    path('appointments/', views.appointments, name='appointments'),
    path('prescribe/<int:patient_id>/', views.prescribe, name='prescribe'),
]