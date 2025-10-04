from django.contrib import admin
from .models import Department, Course, Teacher, Student, Enrollment, Exam, Mark, Attendance

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'department')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('user', 'department')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'user', 'department')
    search_fields = ('roll_number', 'user__username', 'user__first_name', 'user__last_name')

admin.site.register(Enrollment)
admin.site.register(Exam)
admin.site.register(Mark)
admin.site.register(Attendance)
