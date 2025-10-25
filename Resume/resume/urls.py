from django.urls import path
from resume.views import personal,achiev,skil
urlpatterns = [
    path('pers/',personal,name='pers'),
    path('achive/',achiev,name='achive'),
    path('skill/',skil,name='skill'),

]
