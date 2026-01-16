
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from salary_project.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('HomePage/', HomePage, name='HomePage'),
    path('UserSignupPage/', UserSignupPage, name='UserSignupPage'),
    path('UserLoginPage/', UserLoginPage, name='UserLoginPage'),
    path('AddSalaryPage/', AddSalaryPage, name='AddSalaryPage'),
    path('SalaryListPage/', SalaryListPage, name='SalaryListPage'),
    path('EditSalaryPage/<str:pID>', EditSalaryPage, name='EditSalaryPage'),
    path('DeleteSalaryInfo/<str:pID>', DeleteSalaryInfo, name='DeleteSalaryInfo'),
    path('Logout/', Logout, name='Logout'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
