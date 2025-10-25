from django. shortcuts import render
from django.http  import HttpResponse

# Create your views here.
def usecamera(request):
    return render('index.html')

def user(request):
    user = input("Enter the user name")
    d={'abc': user}
    return render(request,'index.html',d)
