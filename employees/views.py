from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Employee

@login_required
def employee_list(request):
    employees = Employee.objects.using('employees_db').all()
    return render(request, "employees/employee_list.html", {"employees": employees})

@login_required
def employee_create(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        position = request.POST["position"]
        Employee.objects.using('employees_db').create(
            name=name,
            email=email,
            position=position,
        )
        return redirect("employee_list")
    return render(request, "employees/employee_form.html")

@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee.objects.using('employees_db'), pk=pk)
    if request.method == "POST":
        employee.name = request.POST["name"]
        employee.email = request.POST["email"]
        employee.position = request.POST["position"]
        employee.save(using='employees_db')
        return redirect("employee_list")
    return render(request, "employees/employee_form.html", {"employee": employee})

@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee.objects.using('employees_db'), pk=pk)
    if request.method == "POST":
        employee.delete(using='employees_db')
        return redirect("employee_list")
    return render(request, "employees/employee_confirm_delete.html", {"employee": employee})