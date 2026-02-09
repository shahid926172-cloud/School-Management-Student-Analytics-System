from django.db import models

# Create your models here.
class students(models.Model):
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)
    section = models.CharField(max_length=5)
    roll_no = models.IntegerField(unique=True)
    dob = models.DateField()
    parent_contact = models.CharField(max_length=15)


    def __str__(self):
        return f"{self.name}({self.rool_no})"