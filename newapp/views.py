from django.shortcuts import render, redirect
from .models import Departments,Doctors
from .forms import BookingForm,RegForm

from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required


def index(request):
    return render(request,'index.html')

def about(request):
    return render (request,'about.html')

@never_cache
@login_required
def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('booking_confirm')  
    else:
        form = BookingForm()

    context = {'form': form}
    return render(request, 'booking.html', context)

@never_cache
@login_required
def booking_confirm(request):
    return render(request, 'bookingconf.html')

def doctors(request):
    dict_doc = {
        'doc': Doctors.objects.all()
    }
    return render (request,'doctors.html',dict_doc)

def contact(request):
    return render (request,'contact.html')

def department(request):
    dict_depart = {
        'dept': Departments.objects.all()
    }
    return render (request,'department.html',dict_depart)

def registerview(request):
    if request.method == 'POST':
        form = RegForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect ('home')
    else:
        form = RegForm()
    return render (request,"reg.html",{'form':form})      

def loginview(requst):
    if requst.method == 'POST':
        form = AuthenticationForm(requst,data=requst.POST)
        if form.is_valid():
            user = form.get_user()
            login(requst,user)
            return redirect('home')                          
    else:
            form = AuthenticationForm()
    return render(requst,'login.html',{'form': form})       

def logoutview(request):
    if 'cart_id' in request.session:
        del request.session['cart_id']
    logout(request)
    return redirect('home')

