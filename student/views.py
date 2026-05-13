from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# LIST
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student/book_list.html', {'students': students})

# CREATE
def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'student/book_form.html', {'form': form})

# UPDATE
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'student/book_form.html', {'form': form})

# DELETE
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect('student_list')
    return render(request, 'student/book_delete.html', {'student': student})