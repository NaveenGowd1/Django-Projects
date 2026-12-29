from django.contrib import admin
from .models import Department, Employee
# Register your models here.


class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('fullname','email', 'department', 'joining_date', 'is_active')
    list_filter = ('department', 'joining_date')
    search_fields = ('fullname', 'department__name')
    list_editable = ('is_active',)
    list_display_links = ('fullname','email')
    ordering = ('joining_date',)
    

admin.site.register(Department)
admin.site.register(Employee, EmployeeAdmin)