from django import forms
from django.forms import widgets
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'
        
        widgets = { 'joining_date' : forms.DateInput(attrs={'type':'date'})}