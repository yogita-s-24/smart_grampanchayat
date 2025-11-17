from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'grampanchayat_app/home.html')

def about(request):
    return render(request, 'grampanchayat_app/about.html')

def contact(request):
    return render(request, 'grampanchayat_app/contact.html')

def services(request):
    return render(request, 'grampanchayat_app/services.html')