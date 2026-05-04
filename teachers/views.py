from django.shortcuts import render, redirect, get_object_or_404
from django.db import IntegrityError
from .models import Teacher, Student

# 🔹 TEACHER LIST
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, "index.html", {"allteachers": teachers})

# 🔹 ADD TEACHER
def add_teacher(request):
    if request.method == "POST":
        try:
            Teacher.objects.create(
                name=request.POST.get('name'),
                subject=request.POST.get('subject'),
                contact=request.POST.get('contact'),
                email=request.POST.get('email'),
                image=request.FILES.get('image')
            )
        except IntegrityError:
            teachers = Teacher.objects.all()
            return render(request, "index.html", {"allteachers": teachers, "error": "Email already exists!"})
        return redirect("teacher_list")
    return redirect("teacher_list")

# 🔹 UPDATE TEACHER
def update_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == "POST":
        try:
            teacher.name = request.POST.get('name')
            teacher.subject = request.POST.get('subject')
            teacher.contact = request.POST.get('contact')
            teacher.email = request.POST.get('email')
            if request.FILES.get('image'):
                teacher.image = request.FILES.get('image')
            teacher.save()
        except IntegrityError:
            teachers = Teacher.objects.all()
            return render(request, "index.html", {"allteachers": teachers, "error": "Email already exists!"})
        return redirect("teacher_list")
    return redirect("teacher_list")

# 🔹 DELETE TEACHER
def delete_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    teacher.delete()
    return redirect("teacher_list")


# 🔹 STUDENT LIST
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student.html', {"allstudents": students})

# 🔹 ADD STUDENT
def add_student(request):
    if request.method == "POST":
        try:
            Student.objects.create(
                name=request.POST.get('name'),
                roll_no=request.POST.get('roll_no'),
                student_class=request.POST.get('student_class'),
                contact=request.POST.get('contact'),
                email=request.POST.get('email')
            )
        except IntegrityError:
            students = Student.objects.all()
            return render(request, "student.html", {"allstudents": students, "error": "Email or Roll No already exists!"})
        return redirect("student_list")
    return redirect("student_list")

# 🔹 UPDATE STUDENT
def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        try:
            student.name = request.POST.get('name')
            student.roll_no = request.POST.get('roll_no')
            student.student_class = request.POST.get('student_class')
            student.contact = request.POST.get('contact')
            student.email = request.POST.get('email')
            student.save()
        except IntegrityError:
            students = Student.objects.all()
            return render(request, "student.html", {"allstudents": students, "error": "Email or Roll No already exists!"})
        return redirect("student_list")
    return redirect("student_list")

# 🔹 DELETE STUDENT
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("student_list")


# 🔹 PRINCIPAL PAGE
def principal_page(request):
    teachers = Teacher.objects.all()
    students = Student.objects.all()
    
    # Add search functionality
    search_teacher = request.GET.get('search_teacher', '')
    search_student = request.GET.get('search_student', '')
    
    if search_teacher:
        teachers = teachers.filter(name__icontains=search_teacher)
    if search_student:
        students = students.filter(name__icontains=search_student)
    
    return render(request, 'principal.html', {
        "teachers": teachers,
        "students": students,
        "total_teachers": Teacher.objects.count(),
        "total_students": Student.objects.count(),
    })