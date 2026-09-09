
from django.db import models

# Create your models here.

class useraccount(models.Model):
    Role_CHOICES = [
        ('employee','employee'),
        ('jobseeker','Job Seeker'),
    ]
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    phonenumber=models.CharField(max_length=100)
    password=models.CharField(max_length=128, default="")
    role =models.CharField(max_length=100,choices=Role_CHOICES)
    def __str__(self):
        return self.firstname


