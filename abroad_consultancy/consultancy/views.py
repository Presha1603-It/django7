from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def home(request):
    return render(request, 'consultancy/home.html')

def services(request):
    return render(request, 'consultancy/services.html')

def contact(request):
    return render(request, 'consultancy/contact.html')