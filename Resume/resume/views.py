from django.shortcuts import render

# Create your views here.
def personal(request):
    return  render(request,'persoanal.html')

def achiev(req):
    return  render(req,'achieve.html')
def skil(req):
    return  render(req,'skills.html')