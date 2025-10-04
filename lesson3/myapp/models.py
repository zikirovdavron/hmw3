from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    CHOISEС = [
        ('admin','ADMIN'),
        ('student','STUDENT'),
        ('teacher','TEACHER')
    ]
    role = models.CharField(max_length=50,choices=CHOISEС,default='student')
    def __str__(self):
        return self.username
    

class Course(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=50)
    teacher = models.CharField(max_length=50)
    students = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

    def __str__(self):
        return self.title