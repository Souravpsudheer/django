from django.shortcuts import render


def movielist(request):
    return render(request,"movielist.html")

def addmovie(request):
    return render(request,"addmovie.html")