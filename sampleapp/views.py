from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    # process
    return HttpResponse("Hello World")

def profile(request):
    return HttpResponse("Hello profile")
def dashboard(request):
    return HttpResponse("Hello dashboard")

def about(request):
    return render(request,'about.html')