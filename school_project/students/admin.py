
from django.contrib import admin
from .models import students

@admin.register(students)


class StudentsAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'student_class', 'section', 'parent_contact')
    search_fields = ('name', 'roll_no')

    