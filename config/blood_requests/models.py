from django.db import models
class BloodRequest(models.Model):
    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    hospital = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    status = models.CharField(max_length=20, default='Pending')
    def __str__(self):
        return f"{self.patient_name} - {self.blood_group}"