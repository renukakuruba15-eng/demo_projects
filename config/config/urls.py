from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from dashboard.views import dashboard_view
from donors.views import donor_list
from blood_requests.views import request_form, request_list
from donors.models import Donor
from blood_requests.models import BloodRequest
from hospitals.models import Hospital
from notifications.models import Notification

def hospital_list(request):
    hospitals = Hospital.objects.all()
    return render(request, 'dashboard/dashboard.html', {
        'total_donors': Donor.objects.count(),
        'available': Donor.objects.filter(is_available=True).count(),
        'total_requests': BloodRequest.objects.count(),
        'pending': BloodRequest.objects.filter(status='Pending').count(),
        'total_hospitals': hospitals.count(),
        'recent_donors': Donor.objects.order_by('-created_at')[:5],
        'recent_requests': BloodRequest.objects.order_by('-created_at')[:5],
    })

def notif_list(request):
    notifs = Notification.objects.all().order_by('-created_at')
    return render(request, 'dashboard/dashboard.html', {
        'total_donors': Donor.objects.count(),
        'available': Donor.objects.filter(is_available=True).count(),
        'total_requests': BloodRequest.objects.count(),
        'pending': BloodRequest.objects.filter(status='Pending').count(),
        'total_hospitals': Hospital.objects.count(),
        'recent_donors': Donor.objects.order_by('-created_at')[:5],
        'recent_requests': BloodRequest.objects.order_by('-created_at')[:5,
    ]})

def login_view(request):
    return render(request, 'accounts/login.html')

def register_view(request):
    return render(request, 'accounts/register.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard_view, name='home'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('donors/', donor_list, name='donor_list'),
    path('blood_requests/', request_list, name='request_list'),
    path('blood_requests/new/', request_form, name='request_form'),
    path('hospitals/', hospital_list, name='hospital_list'),
    path('notifications/', notif_list, name='notif_list'),
    path('accounts/login/', login_view, name='login'),
    path('accounts/register/', register_view, name='register'),
]