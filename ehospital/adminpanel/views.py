from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Facility, Department, Appointment


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('adminpanel:dashboard')
        else:
            messages.error(request, 'Invalid credentials or not an admin')

    return render(request, 'adminpanel/login.html')




def admin_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            user.is_staff = True   # 👈 VERY IMPORTANT (admin)
            user.save()

            messages.success(request, 'Admin registered successfully')
            return redirect('adminpanel:login')

    return render(request, 'adminpanel/register.html')


@login_required
def admin_dashboard(request):
    return render(request, 'adminpanel/dashboard.html')


@login_required
def user_management(request):
    users = User.objects.all()
    return render(request, 'adminpanel/users.html', {'users': users})


@login_required
def facility_management(request):
    facilities = Facility.objects.all()
    return render(request, 'adminpanel/facilities.html', {'facilities': facilities})


@login_required
def appointment_management(request):
    appointments = Appointment.objects.all()
    return render(request, 'adminpanel/appointments.html', {'appointments': appointments})



def admin_logout(request):
    logout(request)
    return redirect('adminpanel:login')