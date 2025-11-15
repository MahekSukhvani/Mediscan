from django.db import models

# Create your models here.

class userrdata(models.Model):
    fnm=models.CharField(max_length=20)
    lnm=models.CharField(max_length=20)
    email=models.EmailField()
    password=models.CharField(max_length=20)
    cpassword=models.CharField(max_length=20)


class checkformdata(models.Model):
    fullname=models.CharField(max_length=20)
    email=models.EmailField()
    phone=models.CharField(max_length=10)
    date=models.DateField()
    address=models.TextField(null=True, blank=True)
    test_name = models.CharField(max_length=100,null=True, blank=True)
    test_price = models.IntegerField(null=True, blank=True)


class Test(models.Model):
    name = models.CharField(max_length=100, unique=True)
    price = models.IntegerField()

class contact(models.Model):
    fname=models.CharField(max_length=20)
    eml=models.EmailField()
    sub=models.CharField(max_length=50)
    add=models.TextField()