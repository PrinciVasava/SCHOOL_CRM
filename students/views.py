from django.shortcuts import render, redirect
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students})

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            course=request.POST['course'],
            phone=request.POST['phone']
        )
        return redirect('student_list')
    return render(request, 'students/add.html')

def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.phone = request.POST['phone']
        student.save()
        return redirect('student_list')

    return render(request, 'students/update.html', {'student': student})

def delete_student(request, id):
    Student.objects.get(id=id).delete()
    return redirect('student_list')
