from django.shortcuts import render

from django.http import HttpResponse
#function based view

# def viewname(request):

def home(request):
    return HttpResponse("welcome")

def index(request):
    return HttpResponse("index")



#class based view