

from django.core.mail import send_mail
from django.db.transaction import commit
from django.shortcuts import render,redirect
from django.views import View

from users.forms import SignupForm




class Home(View):
    def get(self,request):
        return render(request,'home.html')

class AdminHome(View):
    def get(self,request):
        return render(request,'adminhome.html')

class StudentHome(View):
    def get(self,request):
        return render(request,'studenthome.html')

class TeacherHome(View):
    def get(self,request):
        return render(request,'teacherhome.html')

from django.core.mail import send_mail

class Register(View):
    def post(self,request):
        print(request.POST)
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            print('hello')
            user=form_instance.save(commit=False)
            user.is_active=False
            user.save()
            user.generate_otp()

            #send_mail(subject,content,from,to,fail_silently=True)
            send_mail('django_auth_otp',user.otp,
                      'souravpsudheer@gmail.com',
                      [user.email],fail_silently=True)
            return redirect('verify')

    def get(self,request):
        form_instance=SignupForm()
        return render(request,'register.html',{'form':form_instance})

class Userlogin(View):
    def get(self,request):
        return render(request,'login.html')

class Userlogout(View):
    def get(self,request):
        return redirect('home')


from users.models import CustomUser
from django.contrib import messages
class OtpVerification(View):
    def post(self,request):
        o=request.POST['n']
        u=CustomUser.objects.get(otp=o)
        if u:
            u.is_active=True
            u.is_verified=True
            u.otp=None
            u.save()
            return redirect('login')
        else:
            messages.error("Invali otp")
            return redirect('verify')


    def get(self,request):
        return render(request,'verify.html')
