from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def profile(request):
    return HttpResponse('<h1>this is profile page</h1>')

def signin(request):
    return HttpResponse('<h1>this is signin page</h1>')

