from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    city = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    employee_code = models.CharField(max_length=50, unique=True)

class Employee(models.Model):
    emp_num = models.CharField(max_length=50, unique=True)
    designation = models.CharField(max_length=100)
    user = models.OneToOneField(User, on_delete=models.CASCADE)

class Contact(models.Model):
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

class Payroll(models.Model):
    salary = models.IntegerField()
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

