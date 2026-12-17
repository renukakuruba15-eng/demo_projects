from django import forms
from .models import Donor

class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ['name', 'phone', 'city', 'blood_group', 'is_available']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter Full Name'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter Phone Number'}),
            'city': forms.TextInput(attrs={'placeholder': 'Enter City'}),
        }