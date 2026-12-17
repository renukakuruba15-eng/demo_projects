from django.shortcuts import render, redirect
from .models import BloodRequest
def request_list(request):
    requests = BloodRequest.objects.all().order_by('-id')
    return render(request, 'blood_requests/request_list.html', {'requests': requests})
def request_create(request):
    if request.method == 'POST':
        BloodRequest.objects.create(patient_name=request.POST['patient_name'], blood_group=request.POST['blood_group'], hospital=request.POST['hospital'], phone=request.POST['phone'])
        return redirect('request_list')
    return render(request, 'blood_requests/request_form.html')