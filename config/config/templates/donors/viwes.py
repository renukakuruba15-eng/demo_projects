from django.shortcuts import render, redirect
from .models import Donor
def donor_list(request):
    search = request.GET.get('search', '')
    donors = Donor.objects.all()
    if search:
        donors = donors.filter(blood_group__icontains=search) | donors.filter(city__icontains=search)
    return render(request, 'donors/donor_list.html', {'donors': donors})
def donor_create(request):
    if request.method == 'POST':
        Donor.objects.create(name=request.POST['name'], blood_group=request.POST['blood_group'], city=request.POST['city'], phone=request.POST['phone'])
        return redirect('donor_list')
    return render(request, 'donors/donor_form.html')