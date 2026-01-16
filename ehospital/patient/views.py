from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from .models import Patient, Appointment, MedicalRecord, Billing


# =========================
# HOME PAGE
# =========================
def home(request):
    return render(request, 'patient/home.html')


# =========================
# PATIENT REGISTRATION
# =========================
from django.contrib import messages
from django.contrib.auth.models import User


def patient_register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        dob = request.POST.get('dob')

        # ✅ CHECK IF USERNAME EXISTS
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please choose another.")
            return redirect('patient:register')   # ✅ FIXED

        # ✅ CREATE USER
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # ✅ CREATE PATIENT PROFILE
        Patient.objects.create(
            user=user,
            phone=phone,
            address=address,
            date_of_birth=dob
        )

        messages.success(request, "Registration successful. Please login.")
        return redirect('patient:login')   # ✅ FIXED

    return render(request, 'patient/register.html')

# =========================
# PATIENT LOGIN
# =========================
from django.contrib import messages

def patient_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('patient:dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'patient/login.html')


# =========================
# PATIENT LOGOUT
# =========================
def patient_logout(request):
    logout(request)
    return redirect('home')


# =========================
# PATIENT DASHBOARD
# =========================
@login_required
def patient_dashboard(request):
    patient = Patient.objects.get(user=request.user)
    return render(request, 'patient/dashboard.html', {'patient': patient})


# =========================
# BOOK APPOINTMENT
# =========================
@login_required
def book_appointment(request):
    patient = Patient.objects.get(user=request.user)

    if request.method == "POST":
        doctor = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time')

        Appointment.objects.create(
            patient=patient,
            doctor_name=doctor,
            appointment_date=date,
            appointment_time=time
        )

        # ✅ FIXED REDIRECT
        return redirect('patient:dashboard')

    return render(request, 'patient/appointment.html')


# =========================
# MEDICAL HISTORY
# =========================
@login_required
def medical_history(request):
    patient = Patient.objects.get(user=request.user)
    records = MedicalRecord.objects.filter(patient=patient)

    return render(request, 'patient/medical_history.html', {
        'records': records
    })


# =========================
# BILLING DETAILS
# =========================
@login_required
def billing(request):
    patient = Patient.objects.get(user=request.user)
    bills = Billing.objects.filter(patient=patient)

    return render(request, 'patient/billing.html', {
        'bills': bills
    })


# =========================
# HEALTH EDUCATION RESOURCES
# =========================
def health_resources(request):
    return render(request, 'patient/resources.html')