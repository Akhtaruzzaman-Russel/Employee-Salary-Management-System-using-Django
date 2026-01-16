from django.contrib import admin

from payroll.models import *

# Register your models here.

admin.site.register(AuthUserModel)
admin.site.register(SalaryModel)