from django.urls import path
from location.views import locat

urlpatterns=[
    path('location/',locat)
]