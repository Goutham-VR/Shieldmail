from django.shortcuts import render
from Admin.models import *
# Create your views here.
def sum(request):
    if request.method == "POST":
       num1 = int(request.POST.get("txt_num1"))
       num2 = int(request.POST.get("txt_num2"))
       result = num1 + num2
       return render(request,'Basics/Sum.html',{'result':result})
    else:
        return render(request,'Basics/Sum.html')

def ls(request):
    if request.method == "POST":
        num1= int(request.POST.get("txt_num1"))
        num2= int(request.POST.get("txt_num2"))
        largest = max(num1,num2)
        Smallest = min(num1,num2)
        return render(request,'Basics/Ls.html',{'largest':largest,'Smallest':Smallest})
        
    else:
         return render(request,'Basics/Ls.html')
def cal(request):
    if request.method == "POST":
        num1= int(request.POST.get("txt_num1"))
        num2= int(request.POST.get("txt_num2"))
        op= request.POST.get('btn_submit')
        if op == '+':
            result = num1+num2
        elif    op == '-':
                result = num1-num2
        elif   op == '/':
               result = num1/num2
        elif  op =='*':
              result = num1*num2               

        return render(request,'Basics/Cal.html',{'result':result})
    else:
        return render(request,'Basics/Cal.html')
def Salary(request):
    if  request.method == "POST":
        fname= request.POST.get("txt_fname")
        lname=request.POST.get("txt_lname")
        gender= request.POST.get("gender")
        department= request.POST.get("department")
        salary= int(request.POST.get("txt_salary"))
        if gender == "Male":
            name = "Mr " + fname + " " + lname
        elif gender == "Female":
            name = "Mrs " + fname + " " + lname
        
        if salary > 10000:
            TA= salary*.4
            return render(request,'Basics/Salary.html',{'name':name,'gender' : gender,'department' : department,'salary':salary,'TA':TA})
        elif salary > 10000:
            DA= salary*.3
            return render(request,'Basics/Salary.html',{'name':name,'gender' : gender,'department' : department,'salary':salary,'DA':DA})
    else:
        return render(request,'Basics/Salary.html')
def Login(request):
    if request.method == "POST":
        fname=request.POST.get("txt_fname")
        lname= request.POST.get("txt_lname")
        result=str(fname)+" "+str(lname) 
        return render(request,'Basics/Login.html',{'result':result})
        
    else:
         return render(request,'Basics/Login.html')

   
