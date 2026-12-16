from django.shortcuts import render
from donors.models import Donor
from blood_requests.models import BloodRequest
from hospitals.models import Hospital

def dashboard_view(request):
    total_donors = Donor.objects.count()
    available = Donor.objects.filter(is_available=True).count()
    total_requests = BloodRequest.objects.count()
    pending = BloodRequest.objects.filter(status='Pending').count()
    total_hospitals = Hospital.objects.count()
    recent_donors = Donor.objects.order_by('-created_at')[:5]
    recent_requests = BloodRequest.objects.order_by('-created_at')[:5]
    context = {
        'total_donors': total_donors,
        'available': available,
        'total_requests': total_requests,
        'pending': pending,
        'total_hospitals': total_hospitals,
        'recent_donors': recent_donors,
        'recent_requests': recent_requests,
    }
    return render(request, 'dashboard/dashboard.html', context)