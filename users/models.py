from django.db import models

# Create your models here.

class user(models.Model):
    name=models.CharField(max_length=20)
    phone=models.CharField(max_length=15)
    address=models.CharField(max_length=50)
    password=models.CharField(max_length=25)
    role=models.CharField(max_length=10)


