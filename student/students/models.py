from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=50)
    semester = models.IntegerField()
    address = models.TextField()

    def __str__(self):
        return self.full_name
