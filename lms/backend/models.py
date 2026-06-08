from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20,unique=True)

    def __str__(self):
        return f"{self.user.username} - {self.phone}"
    
class Teacher(models.Model):
    name = models.CharField(max_length=100,blank=True,null=True)
    email = models.EmailField(unique=True,blank=True,null=True)
    subject = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField()
    roll_number = models.CharField(max_length=100,blank=True,null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
    
class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    teachers = models.ForeignKey(Teacher,on_delete=models.CASCADE,related_name='course_teacher')

    def __str__(self):
        return self.title
    
class Enrollment(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE, related_name='student_enrollment')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course_enrollment')
    enrollment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} enrolled_in {self.course.name}"
