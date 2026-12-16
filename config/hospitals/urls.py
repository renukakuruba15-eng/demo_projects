from django.urls import path
from django.shortcuts import render
from .models import Hospital

def hospital_list(request):
    hospitals = Hospital.objects.all()
    return render(request, 'dashboard/dashboard.html', {
        'total_donors': 0,
        'available': 0,
        'total_requests': 0,
        'pending': 0,
        'total_hospitals': hospitals.count(),
        'recent_donors': [],
        'recent_requests': [],
    })

urlpatterns = [
    path('', hospital_list, name='hospital_list'),
]