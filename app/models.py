from django.db import models

# Create your models here.
class Datas(models.Model):
    Fullname=models.CharField(max_length=30,default="")
    Email=models.CharField(max_length=50,default="")
    Phonenumber=models.IntegerField(max_length=10,default=0)
    Message= models.CharField(max_length=1000,default="") 