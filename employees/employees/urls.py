from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_employee, name='search_employee'),
    path('<int:id>', views.employee_detail, name="employee_detail"),
    path('add/', views.add_employee, name='add_employee'),
    path('update/<int:id>', views.update_employee, name='edit_employee'),
    path('delete/<int:id>', views.delete_employee, name='delete_employee'),
]