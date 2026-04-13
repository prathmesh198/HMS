from django.db import models

# Create your models here.
from django.db import models
from users.models import User
from doctors.models import Availability

class Booking(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_bookings')
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='patient_bookings')
    slot = models.OneToOneField(Availability, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)