from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
import random
from cryptography.fernet import Fernet
from .crypto_utils import generate_key,  decrypt_file,encrypt_uploaded_file
import socket
import hashlib
from datetime import datetime
import time
from django.http import HttpResponse
# Function to get the public IP address
def get_public_ip():
    import requests
    try:
        response = requests.get('https://api.ipify.org?format=json')
        return response.json()['ip']
    except requests.RequestException as e:
        print("Error:", e)
        return None

# Function to hash password securely (use bcrypt or similar in production)
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def User(request):
    userdata=tbl_user.objects.all()
    dis=tbl_district.objects.all()
    plc = tbl_place.objects.all()
    if request.method=='POST':

        # Get public IP address of the user
        ipaddress = get_public_ip()
        if ipaddress is None:
            return render(request,'Guest/UserRegistration.html',{'msg':"Could not retrieve public IP address."})

        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_c')
        address=request.POST.get('txt_add')
        password=request.POST.get('txt_pwd')

        # Hash the password 
        hashed_password = hash_password(password)

        dob=request.POST.get('txt_d')
        user_place=tbl_place.objects.get(id=request.POST.get("scl_plc"))
        photo=request.FILES.get("file_photo")
        proof=request.FILES.get("file_proof")

        #generate key
        key = Fernet.generate_key().decode()
        tbl_user.objects.create(ip_address=ipaddress,user_key=key,user_name=name,user_contact=contact,user_email=email,user_address=address,user_place=user_place,user_password=hashed_password,user_dob=dob,user_photo=photo,user_proof=proof)
        
        return render(request,'Guest/UserRegistration.html',{'msg':"User Registered Successfully"})
    else:
        
        return render(request,'Guest/UserRegistration.html',{'dis':dis,'plc':plc})  

def Login(request):
    if request.method == "POST":
        email=request.POST.get("txt_e")
        password= request.POST.get("txt_pwd")

        passwordhash=hashlib.sha256(password.encode()).hexdigest()
        ipaddress=get_public_ip()
        print(ipaddress)

        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        usercount=tbl_user.objects.filter(user_email=email,user_password=passwordhash).count()
        
        if admincount>0:
            admindata=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admindata.id
            return redirect('Admin:Homepage')
        elif usercount>0:
            userdata=tbl_user.objects.get(user_email=email,user_password=passwordhash)
            if ipaddress==userdata.ip_address:
                request.session['uid']=userdata.id
                request.session['loginattempt']=0
                userdata.last_login=datetime.now()
                userdata.save()
                return redirect('User:Homepage')
            else:
                return render(request,'Guest/Login.html',{'error':"Current Device IP Address Mismatch"})
        else:
            request.session['loginattempt']+=1
            print("Login Attempt:",request.session['loginattempt'])
            if request.session['loginattempt']>3:
                return redirect('Guest:delay_page')
            elif request.session['loginattempt']==3:
                return render(request,'Guest/Login.html',{'error':"1 More Attempt Left"})
            elif request.session['loginattempt']==2:
                return render(request,'Guest/Login.html',{'error':"2 More Attempt Left"})
            elif request.session['loginattempt']==1:
                return render(request,'Guest/Login.html',{'error':"3 More Attempt Left"})
            return render(request,'Guest/Login.html',{'error':"invalid Credencials"})
    else:
        return render(request,'Guest/Login.html')    

def ajaxplc(request):
    place= tbl_place.objects.filter(district=request.GET.get("did"))
    return render(request,"Guest/AjaxPlace.html",{"place":place})

def index(request):
    request.session['loginattempt']=0
    return render(request,"Guest/index.html")

def delay_page(request):
    # reset attempts before showing page
    request.session['loginattempt'] = 0
    return render(request, "Guest/Delay.html")