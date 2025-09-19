from django.shortcuts import render,redirect
from Guest.models import*
from User.models import*
from django.http import JsonResponse
from datetime import datetime
from cryptography.fernet import Fernet
import hashlib
import base64

def Homepage(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    mail = tbl_mail.objects.filter(user_to=request.session["uid"],mail_status=0)
    for i in mail:
        count = tbl_wishlist.objects.filter(mail=i.id,user=request.session["uid"]).count()
        if count > 0:
            i.status = 1
        else:
            i.status = 0
    return render(request,'User/Homepage.html',{"mail":mail})

def Profile(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    data=tbl_user.objects.get(id=request.session['uid'])
    return render(request,'User/MyProfile.html',{'data':data})

def EditP(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    data=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_c')
        address=request.POST.get('txt_address')

        data.user_name=name
        data.user_email=email
        data.user_contact=contact
        data.user_address=address
        data.save()
        return render(request,'User/EditProfile.html',{'msg':"updated"})
    else:
        return render(request,'User/EditProfile.html',{'data':data})     

def Changep(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    data=tbl_user.objects.get(id=request.session['uid'])
    dbpass=data.user_password
    if request.method=='POST':
        old=request.POST.get('txt_npwd')
        hashold=hashlib.sha256(old.encode()).hexdigest()
        new=request.POST.get('txt_opwd')
        repass=request.POST.get('txt_rpwd')
        if dbpass==hashold:
            if new==repass:
                newpass=hashlib.sha256(new.encode()).hexdigest()
                data.user_password=newpass
                data.save()
                return render(request,'User/Changep.html',{'msg1':"Updated"})
            else:
                return render(request,'User/Changep.html',{'msg':"Password Does Not Match"})
        else:
            return render(request,'User/Changep.html',{'msg':"Incorrect Current Password"})
    else:
        return render(request,'User/Changep.html')


def Complaint(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    cdata= tbl_complaint.objects.all()
    if request.method == "POST":
        userdata=tbl_user.objects.get(id=request.session['uid'])
        title=request.POST.get("txt_title")
        content= request.POST.get("txt_content")

        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,user=userdata)
        return render(request,'User/Complaint.html',{'msg':"Complaint Added"})
    else:
        return render(request,'User/Complaint.html',{"data":cdata})    


                
def delcom(request,did):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    tbl_complaint.objects.get(id=did).delete()
    return redirect('User:Complaint')

def Feedback(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    fdata= tbl_feedback.objects.all()
    if request.method == "POST":
        userdata=tbl_user.objects.get(id=request.session['uid'])
        content= request.POST.get("txt_content")

        tbl_feedback.objects.create(feedback_content=content,user=userdata)
        return render(request,'User/Feedback.html',{'msg':"Feedback Added"})
    else:
        return render(request,'User/Feedback.html',{"data":fdata})    


                
def delfeed(request,did):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    tbl_feedback.objects.get(id=did).delete()
    return redirect('User:Feedback')


def logout(request):
    del request.session['uid']
    return redirect('Guest:Login')


def ajaxmessage(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    user = tbl_user.objects.get(user_email=request.GET.get("to"))
    print(type(user.user_key))
    fernet = Fernet(user.user_key.encode())
    message = request.GET.get("message")
    if message is None:
        return JsonResponse({'msg': "Missing message"}, status=400)
    encryptedtext = fernet.encrypt(message.encode())
    tbl_mail.objects.create(
        user_from=tbl_user.objects.get(id=request.session["uid"]),
        user_to=tbl_user.objects.get(id=user.id),
        mail_subject=request.GET.get("subject"),
        mail_content=encryptedtext,
        mail_time=datetime.now()
    )
    return JsonResponse({'msg':"Mail Send Sucessfully.."})

def starred(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    mail = tbl_mail.objects.filter(tbl_wishlist__user=request.session["uid"],mail_status=0)
    return render(request,"User/Starred.html",{"mail":mail})

def ajaxaddfav(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    mailcount = tbl_wishlist.objects.filter(mail=request.GET.get("mailid"),user=request.session["uid"]).count()
    if mailcount > 0:
        tbl_wishlist.objects.get(mail=request.GET.get("mailid"),user=request.session["uid"]).delete()
        return JsonResponse({"msg":"Mail Remove From Favourite"})
    else:
        tbl_wishlist.objects.create(
            mail=tbl_mail.objects.get(id=request.GET.get("mailid")),
            user=tbl_user.objects.get(id=request.session["uid"])
        )
        return JsonResponse({"msg":"Mail Added To Favourite"})

def deletemail(request, id):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    msg = tbl_mail.objects.get(id=id)
    msg.mail_status = 1
    msg.save()
    return render(request,"User/Homepage.html", {"msg":"Mail Deleted"})

def send(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    mail = tbl_mail.objects.filter(user_from=request.session["uid"],mail_status__lte=1)
    return render(request,"User/Send.html",{"mail":mail})

def deletedmail(request):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    mail = tbl_mail.objects.filter(user_to=request.session["uid"],mail_status=1)
    return render(request,"User/DeletedMail.html",{"mail":mail})

def deletetrashmail(request, id):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    mail = tbl_mail.objects.get(id=id)
    mail.user_to = None
    mail.save()
    return render(request,"User/DeletedMail.html", {"msg":"Mail Deleted"})

def viewmail(request, id):
    if 'uid' not in request.session:
        return redirect("Guest:index")
    if request.method == "POST":
        fernet = Fernet(request.POST.get("txt_key").encode())
        print(fernet)
        mail = tbl_mail.objects.get(id=id)
        print(mail.mail_content)
        cont = fernet.decrypt(mail.mail_content).decode()
        return render(request, "User/ViewMail.html",{"mail":mail,"cont":cont})
    return render(request, "User/ViewMail.html")

