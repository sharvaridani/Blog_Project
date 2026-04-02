from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Employee




def search_name(request, lookup):
    query = request.GET.get('q', '')

    employees = Employee.objects.none()

    if query:
        if lookup == "startswith":
            employees = Employee.objects.filter(fname__startswith=query)

        elif lookup == "contains":
            employees = Employee.objects.filter(fname__contains=query)

    return render(request, 'empapp/result.html', {
        'employees': employees,
        'lookup': lookup,
        'field': 'fname'
    })
def search_age(request, lookup):
    value = request.GET.get('q', '')

    employees = Employee.objects.none()

    if value:
        if lookup == "lte":
            employees = Employee.objects.filter(age__lte=value)

    return render(request, 'empapp/result.html', {
        'employees': employees,
        'lookup': lookup,
        'field': 'age'
    })