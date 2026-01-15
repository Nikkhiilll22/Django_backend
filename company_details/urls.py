from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('employees/', views.get_employees),
    path('employee/<str:emp_num>/', views.get_employee),
    path('top-employees/', views.top_employees),
    path('increment-salary/', views.increment_salary),
]

