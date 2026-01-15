from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model

from .models import Employee, Contact, Payroll

User = get_user_model()


@api_view(['POST'])
def register(request):
    data = request.data

    user = User.objects.create_user(
        username=data['username'],
        password=data['password'],
        email=data['email'],
        city=data['city'],
        phone_number=data['phone_number'],
        employee_code=data['employee_code']
    )

    employee = Employee.objects.create(
        emp_num=data['emp_num'],
        designation=data['designation'],
        user=user
    )

    Contact.objects.create(
        address=data['address'],
        phone=data['contact_phone'],
        email=data['contact_email'],
        employee=employee
    )

    Payroll.objects.create(
        salary=data['salary'],
        employee=employee
    )

    return Response({"message": "User and Employee created"})



@api_view(['GET'])
def get_employees(request):
    employees = Employee.objects.all()
    result = []

    for emp in employees:
        result.append({
            "emp_num": emp.emp_num,
            "designation": emp.designation,
            "username": emp.user.username
        })

    return Response(result)


# =========================
# GET SINGLE EMPLOYEE
# =========================
@api_view(['GET'])
def get_employee(request, emp_num):
    try:
        emp = Employee.objects.get(emp_num=emp_num)
        contact = Contact.objects.get(employee=emp)
        payroll = Payroll.objects.get(employee=emp)

        return Response({
            "emp_num": emp.emp_num,
            "designation": emp.designation,
            "user": {
                "username": emp.user.username,
                "email": emp.user.email,
                "city": emp.user.city
            },
            "contact": {
                "address": contact.address,
                "phone": contact.phone,
                "email": contact.email
            },
            "salary": payroll.salary
        })

    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def top_employees(request):
    payrolls = Payroll.objects.filter(salary__gt=10000)
    return Response([p.employee.emp_num for p in payrolls])


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def increment_salary(request):
    payrolls = Payroll.objects.all()

    for p in payrolls:
        if p.salary < 10000:
            p.salary += 2000
        else:
            p.salary += 5000
        p.save()

    return Response({"message": "Salary updated"})
