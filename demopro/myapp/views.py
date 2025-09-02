from http.client import responses

from django.shortcuts import render

# Create your views here.
# from django.http import HttpResponse, HttpResponse
#
# def home(request):
#     return HttpResponse("home page")
#
# def first(request):
#     return HttpResponse("first page")
#
# def second(request):
#     return HttpResponse("second page")

def home(request):
    context={'name':'arun','age':25}
    return render(request,'home.html',context)
def first(request):
    context={'place':'Thrissur','job':'engineer'}
    return render(request,'first.html',context)
def second(request):
    context={'vehicle':'car','salary':1000}
    return render(request,'second.html',context)