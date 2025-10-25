from django.urls import path
from chat.views import ping


urlpatterns=[
    path('ping/',ping),
]