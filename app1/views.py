from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse('<h1>This is Home page of app1</h1>')


def contact(request):
    return HttpResponse('<h1>This is contact page</h1>')

def about(reuest):
    return HttpResponse('<h1>This is about page of app1</h1>')
