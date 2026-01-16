from django.urls import path
from . import views

app_name = 'patient'

urlpatterns = [
    path('register/', views.patient_register, name='register'),
    path('login/', views.patient_login, name='login'),   
    path('logout/', views.patient_logout, name='logout'),
    path('dashboard/', views.patient_dashboard, name='dashboard'),
    path('appointment/', views.book_appointment, name='appointment'),
    path('medical-history/', views.medical_history, name='medical_history'),
    path('billing/', views.billing, name='billing'),
    path('resources/', views.health_resources, name='resources'),
]