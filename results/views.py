from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Subject, Mark, Result

def calculate_grade(percentage):
    if percentage >= 90: return "A+"
    elif percentage >= 75: return "A"
    elif percentage >= 60: return "B"
    elif percentage >= 50: return "C"
    elif percentage >= 40: return "D"
    else: return "F"

def calculate_result(student):
    marks = Mark.objects.filter(student=student)
    if not marks:
        return
    total = sum(m.marks_obtained for m in marks)
    full = sum(m.total_marks for m in marks)
    percentage = (total / full) * 100
    grade = calculate_grade(percentage)
    Result.objects.update_or_create(
        student=student,
        defaults={"total_marks": total, "percentage": round(percentage, 2), "grade": grade}
    )

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            roll_number=request.POST['roll'],
            department=request.POST['dept']
        )
        return redirect('student_list')
    return render(request, 'add_student.html')

def add_marks(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    subjects = Subject.objects.all()
    if request.method == 'POST':
        for subject in subjects:
            marks_val = request.POST.get(f'marks_{subject.id}')
            if marks_val:
                Mark.objects.update_or_create(
                    student=student, subject=subject,
                    defaults={'marks_obtained': float(marks_val), 'total_marks': 100}
                )
        calculate_result(student)
        return redirect('view_result', student_id=student.id)
    return render(request, 'add_marks.html', {'student': student, 'subjects': subjects})

def view_result(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    calculate_result(student)
    try:
        result = Result.objects.get(student=student)
    except Result.DoesNotExist:
        result = None
    marks = Mark.objects.filter(student=student)
    return render(request, 'result.html', {'student': student, 'result': result, 'marks': marks})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('student_list')
