from django.shortcuts import render
from .models import Donor

def donor_list(request):
    donors = Donor.objects.all()
    blood = request.GET.get('blood')
    city = request.GET.get('city')
    if blood:
        donors = donors.filter(blood_group=blood)
    if city:
        donors = donors.filter(city__icontains=city)
    return render(request, 'donors/donor_list.html', {'donors': donors})