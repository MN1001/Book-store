from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("this is home2")

def about(request):
    return HttpResponse("THIS IS ABOUT2")