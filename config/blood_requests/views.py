from django.shortcuts import render, redirect
from .models import BloodRequest
from donors.models import Donor

def request_form(request):
    if request.method == 'POST':
        BloodRequest.objects.create(
            patient_name=request.POST['patient_name'],
            blood_group=request.POST['blood_group'],
            hospital=request.POST['hospital'],
            city=request.POST['city'],
            units_needed=request.POST['units_needed'],
            phone=request.POST['phone'],
        )
        return redirect('/dashboard/')
    # Matching donors
    blood = request.GET.get('blood')
    matched = Donor.objects.filter(blood_group=blood, is_available=True) if blood else Donor.objects.filter(is_available=True)[:5]
    return render(request, 'blood_requests/request_form.html', {'matched': matched})

def request_list(request):
    reqs = BloodRequest.objects.all().order_by('-created_at')
    return render(request, 'blood_requests/request_form.html', {'requests': reqs, 'matched': Donor.objects.filter(is_available=True)[:5]})