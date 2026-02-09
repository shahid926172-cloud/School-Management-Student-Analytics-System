from django.db import models

# Create your models here.
from django.db import models
from students.models import Student
from django.utils import timezone

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('P', 'Present'),
        ('A', 'Absent'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('student', 'date')  # 🔥 prevents duplicate entries

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"