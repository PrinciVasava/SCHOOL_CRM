from django.shortcuts import render, redirect
from .models import Teacher

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teachers/list.html', {'teachers': teachers})

def add_teacher(request):
    if request.method == "POST":
        Teacher.objects.create(
            name=request.POST['name'],
            subject=request.POST['subject'],
            email=request.POST['email'],
            phone=request.POST['phone']
        )
        return redirect('teacher_list')
    return render(request, 'teachers/add.html')

def update_teacher(request, id):
    teacher = Teacher.objects.get(id=id)

    if request.method == "POST":
        teacher.name = request.POST['name']
        teacher.subject = request.POST['subject']
        teacher.email = request.POST['email']
        teacher.phone = request.POST['phone']
        teacher.save()
        return redirect('teacher_list')

    return render(request, 'teachers/update.html', {'teacher': teacher})

def delete_teacher(request, id):
    Teacher.objects.get(id=id).delete()
    return redirect('teacher_list')
