from django.shortcuts import render, redirect
from .models import Donor
from .forms import DonorForm

def donor_list(request):
    donors = Donor.objects.all().order_by('-created_at')
    blood_group = request.GET.get('blood_group')
    city = request.GET.get('city')

    if blood_group:
        donors = donors.filter(blood_group=blood_group)
    if city:
        donors = donors.filter(city__icontains=city)

    return render(request, 'donors/donor_list.html', {'donors': donors})

def donor_create(request):
    if request.method == 'POST':
        form = DonorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('donor_list')
    else:
        form = DonorForm()
    return render(request, 'donors/donor_form.html', {'form': form})