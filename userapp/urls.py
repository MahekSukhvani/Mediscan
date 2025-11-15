from django.contrib import admin
from django.urls import path,include
from userapp import views

urlpatterns = [
    path('',views.index),
    path('about/',views.about,name='about'),
    path('booktest/<str:test_name>',views.booktest,name='booktest'),
    path('our_doctors/',views.our_doctors,name='our_doctors'),
    path('contact/',views.contactinfo,name='contact'),
    path('signup/',views.signup,name='signup'),
    path('login/',views.login,name='login'),
    path('userlogout/',views.userlogout),
    path('otp/',views.otp,name='otp')
]