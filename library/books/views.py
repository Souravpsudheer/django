from dataclasses import field

from django.shortcuts import render

from books.forms import BooksForm

from books.models import Book



def home(request):
    return render(request,'home.html')

def viewbooks(request):
    b=Book.objects.all()
    context={'books':b}
    return render(request,'viewbooks.html',context)



def addbooks(request):
    if(request.method=="POST"):
        form_instance = BooksForm(request.POST,request.FILES)
        if form_instance.is_valid():
            # data = form_instance.cleaned_data
            #
            # t=data['title']
            # a=data['author']
            # p=data['pages']
            # pr=data['price']
            # l=data['language']
            #
            # print(t,a,p,pr,l)
            #
            # #ORM query to insert data into table
            #
            # #modelname.objects.create(field1=value1,field2=value2...,,)
            #
            # b=Book.objects.create(title=t,author=a,price=pr,pages=p,language=l)
            # b.save()
            form_instance.save()

            return render(request,'home.html')


    if (request.method == "GET"):
        form_instance = BooksForm()
        context = {'form': form_instance}
        return render(request,'addbooks.html',context)