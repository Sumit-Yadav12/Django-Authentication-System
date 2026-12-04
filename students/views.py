from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
from django.core.exceptions import ValidationError
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

from django.contrib.auth.models import User
#username first_name last_name email password

# def login_view(request):
#    if request.method == "POST":
    # username = request.POST.get('username')
    # password = request.POST.get('password')
    # u=authenticate(username=username,password=password)
    # if u is not None:
    #   login(request,u)
    #   return redirect("dashboard")
    # else:
    #    messages.error(request,"username or password does not exist")
# 
#    else:
    # return render(request,'students/login.html')
    # return render(request,'students/login.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        u = authenticate(username=username, password=password)

        if u is not None:
            login(request, u)
            return redirect("dashboard") 
        else:
            messages.error(request, "Username or password does not exist")
            return render(request, 'students/login.html')

    return render(request, 'students/login.html')

def signup_view(request):
     if request.method == "POST":
        u = request.POST.get('username')
        e = request.POST.get('email')
        p = request.POST.get('password')
        if User.objects.filter(email__icontains=e).exists():
           raise ValidationError("email is already exists")
        if User.objects.filter(username__icontains=u).exists():
           raise ValidationError("username already exists")
        a = User.objects.create_user(username=u,email=e,password=p)
        a.save()
        return redirect('login')
     return render(request,'students/signup.html')

@login_required
def dashboard_view(request):
    return render(request,'students/dashboard.html')

@login_required
def logout_view(request):
    return redirect('login')
