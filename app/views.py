from django.shortcuts import render
from django.http import HttpResponse
from app import views

from .models import Datas


# Create your views here.
def home(request):
    return render(request,'home.html')
def home(request):
    return render(request,'home.html')
def HomeB(request):
    return render(request,'HomeB.html')
def HomeC(request):
    return render(request,'HomeC.html')
def HomeD(request):
    return render(request,'HomeD.html')
def about(request):
    return render(request,'about.html')
def aboutA(request):
    return render(request,'aboutA.html')
def solarenergy(request):
    return render(request,'solarenergy.html')
def projects(request):
    return render(request,'projects.html')
def blog(request):
    return render(request,'blog.html')
def solutionslist(request):
    return render(request,'solutionslist.html')
def contactus(request):
    if request.method=="POST":
        Fullname=request.POST['Full name']
        Email=request.POST['Email']
        Phonenumber=request.POST['Phone number']
        Message=request.POST['Message']
        Obj=Datas()
        Obj.Fullname=Fullname
        Obj.Email=Email
        Obj.Phonenumber=Phonenumber
        Obj.Message=Message
        Obj.save()
    return render(request,'contactus.html')
