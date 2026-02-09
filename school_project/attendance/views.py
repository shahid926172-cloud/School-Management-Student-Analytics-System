from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Attendance
from .forms import AttendanceForm
from django.utils import timezone

@login_required
def mark_attendance(request):
    date = timezone.now().date()

    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            attendance = form.save(commit=False)
            attendance.date = date
            attendance.save()
            return redirect('attendance_list')
    else:
        form = AttendanceForm()

    return render(request, 'attendance/mark_attendance.html', {
        'form': form,
        'date': date
    })


@login_required
def attendance_list(request):
    records = Attendance.objects.select_related('student').order_by('-date')
    return render(request, 'attendance/attendance_list.html', {
        'records': records
    })
