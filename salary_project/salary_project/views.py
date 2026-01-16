from django.shortcuts import render, redirect

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required

from django.contrib import messages

from payroll.models import *


def HomePage(req):


    return render(req, "HomePage.html")



def UserSignupPage(req):
    if req.method=="POST":
        CompanyName=req.POST.get("CompanyName")
        UserName=req.POST.get("UserName")
        Email=req.POST.get("Email")
        Password=req.POST.get("Password")
        ConfirmPassword=req.POST.get("ConfirmPassword")

        exist_User=AuthUserModel.objects.filter(username=UserName).exists()

        if exist_User:
            messages.warning(req, "User Already Exist")
            return redirect("UserSignupPage")

        if Password==ConfirmPassword:
            AuthUserModel.objects.create_user(
                company_name=CompanyName,
                username=UserName,
                email=Email,
                password=Password,
            )
            return redirect("UserLoginPage")
        

        else:
            messages.warning(req, "Invalid Credenttial")
            




    return render(req, "UserSignupPage.html")


def Logout(req):
    logout(req)
    messages.success(req, "Log Out Successfully")

    return redirect("UserLoginPage")


def UserLoginPage(req):
    if req.method=="POST":       
        UserName=req.POST.get("UserName")
        Password=req.POST.get("Password")

        user=authenticate(req, username=UserName, password=Password)

        if user:
            login(req, user)
            messages.success(req, "Login Successfully")
            return redirect("AddSalaryPage")
        else:
            messages.warning(req, "Invalid Credential")
            return redirect("UserLoginPage")

    return render(req, "UserLoginPage.html")

@login_required
def AddSalaryPage(req):

    if req.method=="POST":
        EmployeName=req.POST.get("EmployeName")
        BasicSalary=int(req.POST.get("BasicSalary"))
        HRA=int(req.POST.get("HRA"))
        Bonus=int(req.POST.get("Bonus"))
        TaxPercentage=int(req.POST.get("TaxPercentage"))
        EmployeePhoto=req.FILES.get("EmployeePhoto")

        Gross_Salary=BasicSalary+HRA+Bonus

        Net_Salary=Gross_Salary-(Gross_Salary*TaxPercentage/100)


        sdata=SalaryModel(
            employee_name=EmployeName,
            employee_photo=EmployeePhoto,
            basic_salary=BasicSalary,
            hra=HRA,
            bonus=Bonus,
            tax_percentage=TaxPercentage,
            gross_salary=Gross_Salary,
            net_salary=Net_Salary
        )
        sdata.save()
        return redirect("SalaryListPage")

    return render(req, "AddSalaryPage.html")



@login_required
def SalaryListPage(req):

    salarydata=SalaryModel.objects.all()

    context={
        'sdata':salarydata
    }


    return render(req, "SalaryListPage.html", context)


def EditSalaryPage(req, pID):
    
    salarydata=SalaryModel.objects.get(id=pID)

    context={
        'sdata':salarydata
    }



    return render(req, "EditSalaryPage.html", context)


def DeleteSalaryInfo(req, pID):
    salarydata=SalaryModel.objects.get(id=pID)
    salarydata.delete()


    return redirect("SalaryListPage")

