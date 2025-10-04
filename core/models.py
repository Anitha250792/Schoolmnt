from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# -----------------------
# Department
# -----------------------
class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

# -----------------------
# Course
# -----------------------
class Course(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    credits = models.PositiveIntegerField(default=3)

    def __str__(self):
        return f"{self.code} - {self.name}"

# -----------------------
# Teacher
# -----------------------
class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

# -----------------------
# Student
# -----------------------
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=30, unique=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    parents_email = models.EmailField(blank=True)
    courses = models.ManyToManyField(Course, through='Enrollment', blank=True)

    def __str__(self):
        return f"{self.roll_number} - {self.user.get_full_name()}"

# -----------------------
# Enrollment (through table)
# -----------------------
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date_enrolled = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')

# -----------------------
# Exam
# -----------------------
class Exam(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    date = models.DateField()
    total_marks = models.PositiveIntegerField(default=100)

    def __str__(self):
        return f"{self.course.code} - {self.name}"

# -----------------------
# Marks
# -----------------------
class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    marks_obtained = models.FloatField()

    class Meta:
        unique_together = ('student', 'exam')

# -----------------------
# Attendance
# -----------------------
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    present = models.BooleanField(default=False)

    class Meta:
        unique_together = ('student', 'date', 'course')
