from django.urls import path
from camera.views import usecamera,user

urlpatterns=[
    path('camera/',usecamera),
    path('username/',user),
]

