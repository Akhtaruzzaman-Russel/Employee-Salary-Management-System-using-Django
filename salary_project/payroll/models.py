from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.

class AuthUserModel(AbstractUser):
    company_name=models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.username
    




class SalaryModel(models.Model):
    employee_name=models.CharField(max_length=100, null=True)
    employee_photo=models.ImageField(upload_to='Images/', null=True)
    basic_salary=models.PositiveIntegerField(null=True)
    hra=models.PositiveIntegerField(null=True)
    bonus=models.PositiveIntegerField(null=True)
    tax_percentage=models.IntegerField(null=True)
    gross_salary=models.DecimalField(max_digits=8, decimal_places=2)
    net_salary=models.DecimalField(max_digits=8, decimal_places=2)


    def __str__(self):
        return self.employee_name
    
