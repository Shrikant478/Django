from django.db import models

# Create your models here.
class Profile(models.Model):
    name=models.CharField(max_length=70)
    role= models.CharField(max_length=70)
    phoneno=models.IntegerField()
    address=models.CharField(max_length=255)
    job=models.CharField(max_length=70)