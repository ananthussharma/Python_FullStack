from django.urls import path
from . import views

app_name = 'adminpanel'
urlpatterns = [
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),
    path('register/', views.admin_register, name='register'),
    path('dashboard/', views.admin_dashboard, name='dashboard'),
    path('users/', views.user_management, name='user_management'),
    path('facilities/', views.facility_management, name='facility_management'),
    path('appointments/', views.appointment_management, name='appointment_management'),
]