from django.urls import path
import app1.views from home,About,Contact

urlpatterns = [
    path('home/',home),
    path('About/',About),
    path('Contact/',contact),
]