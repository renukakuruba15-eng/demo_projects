from django.urls import path
from django.shortcuts import render
from .models import Notification

def notif_list(request):
    notifs = Notification.objects.all().order_by('-created_at')
    return render(request, 'dashboard/dashboard.html', {
        'total_donors': 0,
        'available': 0,
        'total_requests': 0,
        'pending': 0,
        'total_hospitals': 0,
        'recent_donors': [],
        'recent_requests': [],
    })

urlpatterns = [
    path('', notif_list, name='notif_list'),
]