from django.db import models

# Create your models here.

class Department(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True, null=True, blank=True)
    designation = models.CharField(max_length=50, null=True, default='employee')
    
    emp_img = models.ImageField(upload_to='employee_images/', default = 'employee_images/default.jpeg',null=True, blank=True)
    salary = models.IntegerField()
    age = models.IntegerField()
    
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, blank=True, null=True)
    manager = models.ForeignKey('self', on_delete=models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def fullname(self):
        return f"{self.first_name} {self.last_name}"
    
    