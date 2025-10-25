from django.shortcuts import render

def home(request):
    return render(request,'app1/home.html')
    
def contact(request):
    return render(request,'app1/contact.html')

def About(request):
    return render(request,'app1/about.html')