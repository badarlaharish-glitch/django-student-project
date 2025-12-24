from django.db import models

class Student(models.Model):
    student_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)

    def __str__(self):
        return self.name
