from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('<int:id>', views.employee_detail, name="employee_detail"),
    path('delete/<int:id>', views.delete_employee, name='delete_employee'),
]