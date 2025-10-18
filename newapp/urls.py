
from django.urls import path
from . import views
urlpatterns = [
    path('',views.index, name='home'),
    path('about/',views.about,name='about'),
    path('booking/',views.booking,name='booking'),
    path('doctors/',views.doctors,name='doctors'),
    path('contact/',views.contact, name='contact'),
    path('department/',views.department, name='department'),
    path('register/', views.registerview, name='register'),
    path('login/', views.loginview, name='login'),
    path('logout/', views.logoutview, name='logout'),
    path('booking/confirm/', views.booking_confirm, name='booking_confirm'),
   
]
