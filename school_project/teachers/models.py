from django.db import models

# Create your models here.
class teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=25)

    def __str__(self):
        return f"{self.name} ({self.subject})"