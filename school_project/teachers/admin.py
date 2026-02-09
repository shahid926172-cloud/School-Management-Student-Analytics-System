from django.contrib import admin

# Register your models here.
from .models import teacher

@admin.register(teacher)


class teachersAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject')
