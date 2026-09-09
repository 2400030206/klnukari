from django.db import models

# Create your models here.
class Employerdeatile(models.Model):
    empid=models.CharField(max_length=200,primary_key=True)
    empname=models.CharField(max_length=200)
    emploc=models.CharField(max_length=200)
    empphone=models.CharField(max_length=200)
    empemail=models.CharField(max_length=200)
    def __str__(self):
        return self.empname
