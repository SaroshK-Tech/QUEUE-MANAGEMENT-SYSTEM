from django.http import HttpResponse
from django.shortcuts import redirect, render
from .models import *
from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from django.contrib.auth.models import User





def loads(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        User=authenticate(username=username,password=password)
        
        if User is not None:
            login(request, User)
            return(redirect("/countdisp"))

        else:
            return(render(request,'loads.html'))
    return(render(request,'loads.html'))

def index(request):
    allcounters=counter.objects.all()
    NEWSLine=News.objects.all()
    return render(request,'index22.html',{'counters':allcounters, 'NEWSL':NEWSLine})


def countdisp(request):
    if request.user.is_anonymous:
        return(redirect("/loads"))
    
    query=request.user
    currentcount=counter.objects.filter(CounterName=query)
    allcounters=counter.objects.all()
    return render(request,'countdisp.html',{'counters':allcounters, 'currentC':currentcount})

def inc(request, id):
    inc1=counter.objects.get(CounterName=id)
    inc1.ServingNumber=inc1.ServingNumber+1
    inc1.save()
    return(redirect("/countdisp"))


def dec(request, id):
    inc1=counter.objects.get(CounterName=id)
    inc1.ServingNumber=inc1.ServingNumber-1
    inc1.save()
    return(redirect("/countdisp"))



def reset(request, id):
    inc1=counter.objects.get(CounterName=id)
    inc1.ServingNumber=0
    inc1.save()
    return(redirect("/countdisp"))


def setsCount(request, id):
    if request.GET:
        query=request.GET.get('setCount')
    inc1=counter.objects.get(CounterName=id)
    inc1.ServingNumber=query
    inc1.save()
    return(redirect("/countdisp"))

def uLogOut(request):
    logout(request)
    return(redirect("/countdisp"))