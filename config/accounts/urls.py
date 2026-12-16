from django.urls import path
from django.shortcuts import render

def login_view(request):
    return render(request, 'accounts/login.html')

def register_view(request):
    return render(request, 'accounts/register.html')

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
]