from django.shortcuts import render,redirect,get_object_or_404
from userapp.models import *
from datetime import datetime
from django.core.mail import send_mail
from django.contrib.auth import logout
from laboratory import settings


# Create your views here.


def admin_login(request):
    if request.method=="POST":
        if request.POST["username"] =="mahek" and request.POST["password"]=="mahek_5507":
            print("Login Succesfull!")
            return redirect('admin_dashboard')
        else:
              print("Error! Login Failed!...")
    return render(request,'admin_login.html')

def admin_dashboard(request):
    userdata=userrdata.objects.all()
    u=len(userdata)
    appo=checkformdata.objects.all()
    a=len(appo)
    return render(request,'admin_dashboard.html',{'u':u, 'a':a,'userdata':userdata})

def admin_userdata(request):
    userdata=userrdata.objects.all()
    return render(request,'admin_userdata.html',{'userdata':userdata})

def admin_appointmentinfo(request):
    appo=checkformdata.objects.all()
    return render(request,'admin_appointmentinfo.html',{'appo':appo})


def appointment_reject(request,id):
    appoint=get_object_or_404(checkformdata,id=id)
    appoint.save()
    print("Appointment Reject By Doctor!")
        
    #Email Sending Code
    sub="Appointment REJECTED!"
    msg=f"Dear {appoint.email},\n\nSorry!,\n\nDue to some reason doctor is not available at your given time ,\n\nYour appointment get rescheduled at short term \nThanks & Regards\nMEDISCAN TEAM TEAM\n+91 9664872519 | mediscanportal@gmail.com"
    from_id=settings.EMAIL_HOST_USER
    to_id=[appoint.email]
    
    send_mail(subject=sub,message=msg,from_email=from_id,recipient_list=to_id)

    rejected_ids = request.session.get("rejected_ids", [])
    if id not in rejected_ids:
            rejected_ids.append(id)
    request.session["rejected_ids"] = rejected_ids

    return redirect("admin_appointmentinfo")

def adminlogout(request):
     logout(request)
     return redirect('admin_login')




# Delete user
def delete_user(request, id):
    user = get_object_or_404(userrdata, id=id)
    user.delete()
    return redirect('admin_userdata')