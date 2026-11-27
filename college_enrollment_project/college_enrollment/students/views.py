from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def dashboard(request):
    students = Student.objects.all()

    search = request.GET.get("search", "").strip()
    program = request.GET.get("program", "")
    status = request.GET.get("status", "")

    if search:
        students = students.filter(
            Q(first_name__icontains=search)
            | Q(middle_name__icontains=search)
            | Q(last_name__icontains=search)
            | Q(student_number__icontains=search)
        )
    if program:
        students = students.filter(program=program)
    if status:
        students = students.filter(enrollment_status=status)

    context = {
        "students": students,
        "total_students": Student.objects.count(),
        "enrolled_students": Student.objects.filter(
            enrollment_status="Officially Enrolled"
        ).count(),
        "pending_students": Student.objects.filter(
            enrollment_status="Pending"
        ).count(),
        "total_programs": len(Student.PROGRAMS),
        "programs": Student.PROGRAMS,
        "search": search,
        "selected_program": program,
        "selected_status": status,
    }
    return render(request, "students/dashboard.html", context)


def student_profile(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/student_profile.html", {"student": student})


def enroll_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, "Student successfully added!")
            return redirect("student_profile", pk=student.pk)
    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Enroll New Student"},
    )


def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student information updated successfully!")
            return redirect("student_profile", pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Edit Student Information"},
    )
