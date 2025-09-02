from math import factorial

from django.shortcuts import render

def addition(request):
    if request.method=="POST":
        print(request.POST)
        n1=request.POST['n1']
        n2=request.POST['n2']
        r=int(n1)+int(n2)
        context={'result':r}
        return render(request,'addition.html',context)




    if request.method=="GET":
        return render(request,'addition.html')



def factorial(request):
    if request.method == 'POST':
        print(request.POST)
        num=int(request.POST.get("number"))
        fact=1
        for i in range(1,num+1):
            fact*=i
        context={'result':fact}
        return render(request,'factorial.html',context)


    if request.method=='GET':
         return render(request,'factorial.html')
