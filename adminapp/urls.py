from django.contrib import admin
from django.urls import path,include
from adminapp import views

urlpatterns = [
    path('',views.admin_login,name="admin_login"),
    path('admin_dashboard/',views.admin_dashboard,name="admin_dashboard"),
    path('admin_userdata/',views.admin_userdata,name="admin_userdata"),
    path('admin_appointmentinfo/',views.admin_appointmentinfo,name="admin_appointmentinfo"),
    path('appointment_reject/<int:id>',views.appointment_reject,name="appointment_reject"),
    path('adminlogout/',views.adminlogout,name="adminlogout"),
    path('delete_user/<int:id>/', views.delete_user, name="delete_user"),

]
