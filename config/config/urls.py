from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def home(request):
    return redirect('/donors/')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('donors/', include('donors.urls')),
    path('blood_requests/', include('blood_requests.urls')),
    path('hospitals/', include('hospitals.urls')),
]
