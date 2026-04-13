from django.shortcuts import render, redirect
from doctors.models import Availability
from .models import Booking
from django.db import transaction
import requests


def patient_dashboard(request):
    slots = Availability.objects.filter(is_booked=False)
    return render(request, 'patient_dashboard.html', {'slots': slots})


@transaction.atomic
def book_slot(request, slot_id):
    slot = Availability.objects.select_for_update().get(id=slot_id)

    if slot.is_booked:
        return redirect('patient_dashboard')

    
    slot.is_booked = True
    slot.save()

   
    Booking.objects.create(
        doctor=slot.doctor,
        patient=request.user,
        slot=slot
    )

    
    url = "http://localhost:3000/dev/send-email"

    data = {
        "action": "BOOKING_CONFIRMATION",
        "to_email": request.user.email if request.user.email else "test@gmail.com",
        "name": request.user.username
    }

    try:
        requests.post(url, json=data)
    except:
        print("Email service not running")

    return redirect('patient_dashboard')