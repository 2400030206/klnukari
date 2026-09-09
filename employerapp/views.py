from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Employerdeatile


def employerapphomepage(request):
    return render(request, 'employerapp/employerhomepage.html')


def crudfunction(request):
    employees = Employerdeatile.objects.all()
    return render(request, 'employerapp/crud.html', {'employees': employees})


def crud_insert(request):
    if request.method == "POST":
        empid = request.POST.get('empid')
        empname = request.POST.get('empname')
        emplocation = request.POST.get('emploc')
        empphone = request.POST.get('empphone')
        empemail = request.POST.get('empemail')

        Employerdeatile.objects.create(
            empid=empid,
            empname=empname,
            emploc=emplocation,
            empphone=empphone,
            empemail=empemail,
        )
        return redirect('crudfunction')

    return redirect('crudfunction')


def read_employee(request):
    employees = Employerdeatile.objects.all()   # for dropdown
    selected_emp = None
    if request.method == "POST":
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdeatile.objects.filter(empid=read_empid).first()
    context = {
        'employees': employees,
        'selected_emp': selected_emp
    }
    return render(request, 'employerapp/crud.html', context)


def update_employee(request):
    employees = Employerdeatile.objects.all()   # for dropdown
    select_emp = None
    update_msg = None
    if request.method == "POST":
        empid = request.POST.get('empid') or request.POST.get('update_empid')
        select_emp = Employerdeatile.objects.filter(empid=empid).first()
        if "fetch" in request.POST or "search_update" in request.POST:
            pass
        elif ("update" in request.POST or "submit_update" in request.POST) and select_emp:
            select_emp.empname = request.POST.get('empname') or request.POST.get('update_empname')
            select_emp.emploc = request.POST.get('emploc') or request.POST.get('update_emploc')
            select_emp.empphone = request.POST.get('empphone') or request.POST.get('update_empphone')
            select_emp.empemail = request.POST.get('empemail') or request.POST.get('update_empemail')
            select_emp.save()
            messages.success(request, 'Employee updated successfully')
            update_msg = 'Employee updated successfully'

    context = {
        'employees': employees,
        'update_emp': select_emp,
        'update_msg': update_msg,
    }
    return render(request, 'employerapp/crud.html', context)



def delete_employee(request):
    employees = Employerdeatile.objects.all()   # for dropdown
    delete_emp = None
    if request.method == "POST":
        if 'search_delete' in request.POST:
            delete_empid = request.POST.get('delete_empid')
            delete_emp = Employerdeatile.objects.filter(empid=delete_empid).first()
        elif 'submit_delete' in request.POST:
            delete_empid = request.POST.get('delete_empid')
            emp = Employerdeatile.objects.filter(empid=delete_empid).first()
            if emp:
                emp.delete()
                return redirect('crudfunction')

    context = {
        'employees': employees,
        'delete_emp': delete_emp
    }
    return render(request, 'employerapp/crud.html', context)
