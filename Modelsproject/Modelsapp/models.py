
from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=30)
    salary = models.IntegerField()
    city = models.CharField(max_length=30)
    age = models.IntegerField()
    email = models.EmailField(blank=True, null=True,unique=True)


