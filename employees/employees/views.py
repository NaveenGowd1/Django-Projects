from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee
from django.shortcuts import get_object_or_404, redirect
from .forms import EmployeeForm


# Create your views here.
# def home(request):
    
#     employees = Employee.objects.all().filter(is_active=False)
#     print(employees)
    
#     # for obj in employees:
#     #     print(obj.fullname())
#     #     print(obj.email)
    
#     return HttpResponse("Welcome to the Employee Management System!")

def home(request):
    employees = Employee.objects.all()
    context = {
        'employees': employees
    }
    return render(request, 'home.html', context= context)

def employee_detail(request, id):
    employee = Employee.objects.get(id=id)
    context = {
        'employee': employee
    }
    return render(request, 'employee_detail.html', context=context)

def delete_employee(request, id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('home')

def add_employee(request):
    
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else: 
        form = EmployeeForm()
    
    context = {
        'form' : form
    }
    return render(request, 'add_employee.html', context=context)

def update_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    
    if request.method == "POST":
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else:
        form = EmployeeForm(instance=employee)
        
    context = {'form':form}
    
    return render(request, 'edit_employee.html', context)

def search_employee(request):
    employees = Employee.objects.all()
    query = request.GET.get('query')
    if query:
        employees = employees.filter(first_name__icontains=query) | employees.filter(email__icontains=query) | employees.filter(last_name__icontains=query) | employees.filter(designation__icontains=query)
    
    context = {
        'employees': employees
    }
    return render(request, 'home.html', context=context)

