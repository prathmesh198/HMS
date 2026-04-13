from django.shortcuts import render

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .models import User
from doctors.models import Availability
from django.contrib.auth import get_user_model

User = get_user_model()
from django.contrib.auth import logout

def user_logout(request):
    logout(request)
    return redirect('home')
def home(request):
    doctors = User.objects.filter(role='doctor')

    doctor_data = []

    for doctor in doctors:
        slots = Availability.objects.filter(doctor=doctor, is_booked=False)

        doctor_data.append({
            'doctor': doctor,
            'has_available': slots.exists(),
        })

    return render(request, 'home.html', {'doctor_data': doctor_data})
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .models import User

import requests   

def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        specialization = request.POST.get('specialization')
        experience = request.POST.get('experience')
        profile_image = request.FILES.get('profile_image')

        # check duplicate user
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {
                'error': 'Username already exists!'
            })

        # create user
        user = User.objects.create_user(
            username=username,
            password=password,
            role=role,
            specialization=specialization if role == 'doctor' else None,
            experience=experience if role == 'doctor' else None,
            profile_image=profile_image if role == 'doctor' else None
        )

        # 🔥 CALL SERVERLESS EMAIL API
        url = "http://localhost:3000/dev/send-email"

        data = {
            "action": "SIGNUP_WELCOME",
            "to_email": user.email if user.email else "test@gmail.com",
            "name": user.username
        }

        try:
            requests.post(url, json=data)
        except:
            print("Email service not running")

        login(request, user)
        return redirect('dashboard')

    return render(request, 'signup.html')


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


def dashboard(request):
    if request.user.role == 'doctor':
        return redirect('doctor_dashboard')
    return redirect('patient_dashboard')