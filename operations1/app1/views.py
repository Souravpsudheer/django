from math import factorial

from django.shortcuts import render

from app1.forms import AdditionForm

from app1.forms import BmiForm

from app1.forms import SignupForm

from app1.forms import CalorieForm


def addition(request):

    if request.method=="POST":
        print(request.POST)

        #creating form object using submitted data
        form_instance=AdditionForm(request.POST)

        #check whether the submitted data is valid
        if form_instance.is_valid():

          #Access the data

            data=form_instance.cleaned_data
            print(data)

            n1=data['num1']
            n2=data['num2']
            s=int(n1)+int(n2)
            context={'result':s}


            return render(request,'addition.html',context)



    if(request.method=="GET"):
        form_instance=AdditionForm()
        context={'form':form_instance}
        return render(request,'addition.html',context)




# def factorial(request):
#     if request.method == 'POST':
#         print(request.POST)
#         num=int(request.POST.get("number"))
#         fact=1
#         for i in range(1,num+1):
#             fact*=i
#         context={'result':fact}
#         return render(request,'factorial.html',context)
#
#
#     if request.method=='GET':
#          return render(request,'factorial.html')


def bmi(request):
    if(request.method=="POST"):
        form_instance=BmiForm(request.POST)

        if form_instance.is_valid():
            data=form_instance.cleaned_data
            w=data['weight']
            h=data['height']
            b=int(w)/((int(h)/100)**2)
            context={'result':b}
        return render(request, 'bmi.html',context)




    if (request.method == "GET"):
        form_instance =BmiForm()
        context={'form': form_instance}
        return render(request,'bmi.html',context)




def signup(request):
    if (request.method == "POST"):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u=data['username']
            p=data['password']
            e=data['email']
            g=data['gender']
            r=data['role']
            print(u,p,e,g,r)
            return render(request,'signup.html')




    if(request.method=="GET"):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'signup.html',context)




def calorie(request):
    if (request.method == "POST"):
        form_instance = CalorieForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            w = data['weight']
            h = data['height']
            a = data['age']
            g = data['gender']
            ac = data['activity']
            print(w, h, a, g, ac)

            if (g == "male"):
                bmr=10 * float(w) + 6.25 * float(h) - 5 * float(a) + 5

            else:
                bmr=10 * float(w) + 6.25 * float(h) - 5 * float(a) - 161


            c = bmr * float(ac)
            print(c)

            context={'calorie':c}

            return render(request, 'calorie.html',context)


    if(request.method=="GET"):
        form_instance=CalorieForm()
        context={'form':form_instance}
        return render(request,'calorie.html',context)