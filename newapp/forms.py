from django import forms
from .models import Booking
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from datetime import date


class DateInput(forms.DateInput):
    input_type = 'date'

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-control'}),
            'patient_phone': forms.TextInput(attrs={'class': 'form-control','maxlength':'10','pattern': '\d{10}','title': 'Enter a 10-digit mobile number' }),
            'patient_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'select_Doc': forms.Select(attrs={'class': 'form-control'}),
            'booking_date': DateInput(attrs={'class': 'form-control', 'min': date.today().strftime('%Y-%m-%d')}),
        }
        labels = {
            'patient_name': 'Patient Name',
            'patient_phone': 'Mobile Number',
            'patient_email': 'Email',
            'select_Doc': 'Doctor Name',
            'booking_date': 'Booking Date',
        }

        
        
class RegForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class meta:
        model = User
        feilds = ['username','email','password1','password1']