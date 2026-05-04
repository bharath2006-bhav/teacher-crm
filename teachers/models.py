from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    contact = models.CharField(max_length=15, null=True, blank=True)
    email = models.EmailField()
    image = models.ImageField(upload_to="teachers/", null=True, blank=True)
    
    
    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20)
    student_class = models.CharField(max_length=50)
    contact = models.CharField(max_length=15)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.name} - {self.roll_no}"