from django.shortcuts import render,redirect

from django.views import View
class Home(View):
    def get(self,request):
        if request.user.is_authenticated:
            u=request.user
            print(u)
        return render(request,'home.html')

from users.forms import SignupForm

from django.contrib.auth.forms import UserCreationForm
class Register(View):
    def get(self,request):
        form_instance=SignupForm()
        return render(request,'register.html',{'form':form_instance})
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('home')

from users.forms import LoginForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
class Userlogin(View):
    def post(self,request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            name=form_instance.cleaned_data['username']
            pwd=form_instance.cleaned_data['password']
            user=authenticate(username=name,password=pwd)


            if user:
                login(request,user)
                return redirect('home')
            else:
                #print("invalid credentials")
                messages.error(request,'invalid credentials,please enter valid username and password')
                return render(request,'login.html',{'form':form_instance})

    def get(self,request):
        form_instance=LoginForm()
        return render(request,'login.html',{'form':form_instance})



class Userlogout(View):
    def get(self,request):
        logout(request)
        return redirect('login')