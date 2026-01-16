from django.db import models
from django.contrib.auth.models import User

class Facility(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)

    def _str_(self):
        return self.name


class Department(models.Model):
    facility = models.ForeignKey(Facility, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def _str_(self):
        return self.name


class Appointment(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_patient')
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_doctor')
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, default='Pending')

    def _str_(self):
        return f"{self.patient.username} - {self.date}"