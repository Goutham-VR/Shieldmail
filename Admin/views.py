from django.shortcuts import render,redirect
from Admin.models import*
from Guest.models import*
from User.models import*
# Create your views here.
def District(request):
    disdata=tbl_district.objects.all()
    if request.method=='POST':
        district=request.POST.get('txt_district')

        #insert method
        tbl_district.objects.create(district_name=district)
        return render(request,'Admin/District.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/District.html',{'data':disdata})

def deldis(request,did):    
    tbl_district.objects.get(id=did).delete()  
    return redirect('Admin:District')

def editdis(request,eid):  
    disdata=tbl_district.objects.all()

    editdis=tbl_district.objects.get(id=eid)
    if request.method=='POST':
        district=request.POST.get('txt_district')
        editdis.district_name=district
        editdis.save()
        return redirect('Admin:District')
    else:
        return render(request,'Admin/District.html',{'data':disdata,'editdata':editdis}) 




def Category(request):
    dtcat=tbl_category.objects.all()
    if request.method=='POST':
        category=request.POST.get('txt_category')
        tbl_category.objects.create(category_name=category)
        return render(request,'Admin/Category.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Category.html',{'data':dtcat}) 

def editcat(request,eid):  
    dtcat=tbl_category.objects.all()

    editdata=tbl_category.objects.get(id=eid)
    if request.method=='POST':
        category=request.POST.get('txt_category')
        editdata.category_name=category
        editdata.save()
        return redirect('Admin:Category')
    else:
        return render(request,'Admin/Category.html',{'data':dtcat,'editdata':editdata}) 


def dtcat(request,did):    
    tbl_category.objects.get(id=did).delete()
    return redirect('Admin:Category')
    

def Place(request):
    placedata=tbl_place.objects.all()#for select place data
    dtcat=tbl_category.objects.all()#dropdown
    if request.method =='POST':
        category=tbl_category.objects.get(id=request.POST.get('scl_dep'))
        place = request.POST.get('txt_place')
        tbl_place.objects.create(place_name=place,district=district)
        return render(request,'Admin/Place.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/Place.html',{'dis':dtcat,'plc':placedata})    

def dtplc(request,did):    
    tbl_place.objects.get(id=did).delete()
    return redirect('Admin:Place')

def editplc(request,eid):  
    dtplc=tbl_place.objects.all()
    dtdis=tbl_district.objects.all()

    editdata=tbl_place.objects.get(id=eid)
    if request.method=='POST':
        place=request.POST.get('txt_place')
        district=tbl_district.objects.get(id=request.POST.get('scl_dep'))

        editdata.place_name=place
        editdata.district=district
        editdata.save()
        return redirect('Admin:Place')
    else:
        return render(request,'Admin/Place.html',{'plc':dtplc,'editdata':editdata,'dis':dtdis})    
    
def Subc(request):
    subcdata=tbl_subcategory.objects.all()#for select categry data
    catdata=tbl_category.objects.all()#dropdown
    if request.method =='POST':
        category=tbl_category.objects.get(id=request.POST.get('scl_dep'))
        subcategory = request.POST.get('txt_subc')
        tbl_subcategory.objects.create(subcategory_name=subcategory,category=category)
        return render(request,'Admin/Subc.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/Subc.html',{'cat':catdata,'data':subcdata})

def dtsub(request,did):    
    tbl_subcategory.objects.get(id=did).delete()
    return redirect('Admin:Subc')   

  
def editsub(request,eid):
    dtsub=tbl_subcategory.objects.all()
    dtcat=tbl_category.objects.all()

    editdata=tbl_subcategory.objects.get(id=eid)
    if request.method=='POST':
        subcategory=request.POST.get('txt_subc')
        category=tbl_category.objects.get(id=request.POST.get('scl_dep'))

        editdata.subcategory_name=subcategory
        editdata.category=category
        editdata.save()
        return redirect('Admin:Subc')
    else:
        return render(request,'Admin/Subc.html',{'data':dtsub,'editdata':editdata,'cat':dtcat})    
        
def Admin(request):
    dtadmin=tbl_admin.objects.all()
    if request.method == "POST":
        name= request.POST.get("txt_name")
        email= request.POST.get("txt_email")
        password=request.POST.get('txtpwd')
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return render(request,'Admin/Admin.html',{'msg':"inserted"})
    else:
        
        return render(request,'Admin/Admin.html',{'data':dtadmin})

def dtadmin(request,did):   
    tbl_admin.objects.get(id=did).delete()
    return redirect('Admin:Admin')  

def user(request):
    data=tbl_user.objects.all()
    return render(request,'Admin/UserList.html',{'data':data})

def Homepage(request):
    return render(request,'Admin/Homepage.html')    

def Complaint(request):
   data=tbl_complaint.objects.all()
   return render(request,'Admin/UserComplaint.html',{'data':data})

def Reply(request,rid):
    data=tbl_complaint.objects.get(id=rid)
    if request.method=="POST":
        Reply=request.POST.get("txt_reply")
        data.complaint_Reply=Reply
        data.complaint_status=1
        data.save()
        return render(request,'Admin/Reply.html',{'msg':"Replied"})
    else:
        return render(request,'Admin/Reply.html')    


def Feedback(request):
    data=tbl_feedback.objects.all()
    return render(request,'Admin/Feedback.html',{'data':data})
        

def Logout(request):
    del request.session['uid']
    return redirect('Guest:Login')