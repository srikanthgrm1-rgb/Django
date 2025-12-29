from django.db import models
from datetime import *

# Create your models here.

class Course_type(models.Model):
    course_type=models.CharField(max_length=50,null=True,blank=True)
    def __str__(self):
        return str(self.course_type)

class Courses(models.Model):
    course_type=models.ForeignKey(Course_type,on_delete=models.CASCADE,null=True,blank=True)
    course_name=models.CharField(max_length=50,null=True,blank=True)

    def __str__(self):
        return str(self.course_name)

class Student_details(models.Model):
    Student_id=models.CharField(max_length=100,null=True,blank=True)
    Student_name=models.CharField(max_length=100,null=True,blank=True)
    Student_email=models.EmailField(max_length=200,null=True,blank=True)
    Student_mobile=models.CharField(max_length=10,null=True,blank=False)
    Student_password=models.CharField(max_length=100,null=True,blank=True)
    Student_courses=models.ManyToManyField(Courses,null=True,blank=True)
    Student_profile=models.ImageField(upload_to="student_profile",null=False,blank=False)
    Enrollment_date_time=models.DateTimeField(default=datetime.now())
    Course_validity=models.DateField(default=date.today())