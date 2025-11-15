from django.shortcuts import render,redirect,get_object_or_404
from .forms import *
from django.contrib.auth import logout
import random
from .models import *
from django.core.mail import send_mail
from laboratory import settings
from django.core.mail import send_mail

# Create your views here.

def index(request):
    user=request.session.get("user")
    return render(request,'index.html',{'user':user})

def about(request):
    return render(request,'about.html')

def booktest(request,test_name):
      # Get the selected test from the Test model
    test = get_object_or_404(Test, name=test_name)

    if request.method == 'POST':
        form = checkupform(request.POST)
        if form.is_valid():
            form.save()
            print("DAta Saved Succesfully")

            sub="Booking Conformation"
            msg=f"Dear User!\n\nYour {test_name} Booking Has been Conformed , please Visit Our Destination Tommorow At Morning Between 7am To 11am Or At Evening Between 6pm to 8pm \n\n\nThanks For Visiting Our Services \nThanks & Regards\nMediScan Team\n+91 9664872519 | mediscanportal@gmail.com"
            from_mail=settings.EMAIL_HOST_USER
            to_mail=[request.POST["email"]]
            
            send_mail(subject=sub,message=msg,from_email=from_mail,recipient_list=to_mail)

            return redirect('/')  
        else:
            print(form.errors)  # For debugging
    else:
        # Prefill test_name and test_price using initial
        form = checkupform(initial={'test_name': test.name, 'test_price': test.price})

    return render(request, 'booktest.html', {'form': form, 'test_name': test.name, 'test_price': test.price})


def our_doctors(request):
    return render(request,'our_doctors.html')

def contactinfo(request):
    if request.method=="POST":
        formdata=contactform(request.POST)
        if formdata.is_valid():
            formdata.save()
            print("Data Send Succesfully!")
            return redirect('contact')
        else:
            print(formdata.errors)

    return render(request,'contactinfo.html')

def login(request):

    if request.method=='POST':
        eml=request.POST['email']
        pas=request.POST['password']

        data=userrdata.objects.filter(email=eml,password=pas)

        if data.exists():
            print('Login SUccess')
            request.session["user"]=eml
            return redirect('/')
        else:
            print('Can not able to login')


    return render(request,'login.html')

def signup(request):

    if request.method=='POST':
        user=userform(request.POST)
        if user.is_valid():
            # Store form data in session
            request.session['form_data'] = request.POST  

            #otp verify

            otp=random.randint(1111,9999)
            request.session['otp'] = otp 

            sub="Your One Time Pasword"
            msg=f"Dear User!\n\nThanks for register our service!\nFor account verification, Your one time password is {otp}.\n\nThanks & Regards\nMediScan Team\n+91 9664872519 | mediscanportal@gmail.com"
            from_email=settings.EMAIL_HOST_USER
            to_email=[request.POST["email"]]

            send_mail(subject=sub,message=msg,from_email=from_email,recipient_list=to_email)
            print("Mail Send Succesfully")
            return redirect('otp')
    

        else:
            print(user.errors)


    return render(request,'signup.html')


def userlogout(request):
    logout(request)
    return redirect('login')

def otp(request):
    if request.method == 'POST':
        # Get each digit from 4 input boxes
        digit1 = request.POST.get('otp1', '')
        digit2 = request.POST.get('otp2', '')
        digit3 = request.POST.get('otp3', '')
        digit4 = request.POST.get('otp4', '')

        entered_otp = f"{digit1}{digit2}{digit3}{digit4}"
        otp = request.session.get('otp')                 
        form_data = request.session.get('form_data')     

        if otp and str(otp) == str(entered_otp):               
            form = userform(form_data)                
            if form.is_valid():                          
                form.save()                              
                print("Signup Successfully & Data Saved!")
                request.session.pop('otp', None)
                request.session.pop('form_data', None)

                return redirect("login")   
            else:
                print(form.errors)             
        else:
            print("Error! OTP Verification failed... Try again!")
    
    return render(request,'otp.html')

