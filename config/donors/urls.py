from django.urls import path
from .views import donor_list

urlpatterns = [
    path('', donor_list, name='donor_list'),
]