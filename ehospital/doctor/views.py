from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Doctor, DoctorAppointment, Prescription
from patient.models import Patient

# REGISTER
def doctor_register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        specialization = request.POST.get('specialization')
        phone = request.POST.get('phone')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('doctor:register')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        # ✅ THIS IS CRITICAL
        Doctor.objects.create(
            user=user,
            specialization=specialization,
            phone=phone
        )

        messages.success(request, "Doctor registered successfully")
        return redirect('doctor:login')

    return render(request, 'doctor/register.html')


# LOGIN
def doctor_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            # 🔥 AUTO-CREATE DOCTOR PROFILE IF MISSING
            Doctor.objects.get_or_create(
                user=user,
                defaults={
                    'specialization': 'General',
                    'phone': '0000000000'
                }
            )

            return redirect('doctor:dashboard')

    return render(request, 'doctor/login.html')


# LOGOUT
def doctor_logout(request):
    logout(request)
    return redirect('doctor:login')


# DASHBOARD
@login_required
def dashboard(request):
    doctor = Doctor.objects.filter(user=request.user).first()

    if not doctor:
        messages.error(request, "Complete registration first")
        return redirect('doctor:register')

    return render(request, 'doctor/dashboard.html', {'doctor': doctor})


# PATIENT MANAGEMENT
@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'doctor/patients.html', {'patients': patients})


# APPOINTMENTS
@login_required
def appointments(request):
    doctor = Doctor.objects.get(user=request.user)
    appointments = DoctorAppointment.objects.filter(doctor=doctor)
    return render(request, 'doctor/appointments.html', {'appointments': appointments})


# E-PRESCRIPTION
@login_required
def prescribe(request, patient_id):
    doctor = Doctor.objects.get(user=request.user)
    patient = Patient.objects.get(id=patient_id)

    if request.method == "POST":
        medicine = request.POST['medicine']
        notes = request.POST['notes']

        Prescription.objects.create(
            doctor=doctor,
            patient=patient,
            medicine=medicine,
            notes=notes
        )

        messages.success(request, "Prescription sent successfully")
        return redirect('doctor:patients')

    return render(request, 'doctor/prescribe.html', {'patient': patient})
