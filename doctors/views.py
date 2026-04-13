from django.shortcuts import render,redirect
from django.shortcuts import render, get_object_or_404
from users.models import User
from .models import Availability




def doctor_dashboard(request):
    slots = Availability.objects.filter(doctor=request.user)

    if request.method == "POST":
        date = request.POST.get('date')
        start = request.POST.get('start')
        end = request.POST.get('end')

        if not date or not start or not end:
            return render(request, 'doctor_dashboard.html', {
                'slots': slots,
                'error': 'All fields are required!'
            })

        Availability.objects.create(
            doctor=request.user,
            date=date,
            start_time=start,
            end_time=end
        )

        return redirect('doctor_dashboard')

    return render(request, 'doctor_dashboard.html', {'slots': slots})



def doctor_profile(request, doctor_id):
    doctor = get_object_or_404(User, id=doctor_id, role='doctor')

    slots = Availability.objects.filter(
        doctor=doctor,
        is_booked=False
    )

    return render(request, 'doctor_profile.html', {
        'doctor': doctor,
        'slots': slots
    })