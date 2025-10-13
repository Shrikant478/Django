from django.shortcuts import render

# Create your views here.
def learndjango(req):
    return render(req,'app3/django.html')