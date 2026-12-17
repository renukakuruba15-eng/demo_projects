from django.shortcuts import render
from .models import Hospital
def hospital_list(request):
    search = request.GET.get('search', '')
    hospitals = Hospital.objects.all()
    if search:
        hospitals = hospitals.filter(name__icontains=search) | hospitals.filter(city__icontains=search)
    return render(request, 'hospitals/hospital_list.html', {'hospitals': hospitals})