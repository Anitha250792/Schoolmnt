from django.views.generic import TemplateView, DetailView, CreateView
from .models import Student, Mark, Attendance

# Dashboard
class DashboardView(TemplateView):
    template_name = 'core/dashboard.html'

# Student detail
class StudentDetailView(DetailView):
    model = Student
    template_name = 'core/student_detail.html'

# Add Mark
class MarkCreateView(CreateView):
    model = Mark
    fields = ['student', 'exam', 'marks_obtained']
    template_name = 'core/add_mark.html'
    success_url = '/'

# Add Attendance
class AttendanceCreateView(CreateView):
    model = Attendance
    fields = ['student', 'course', 'date', 'present']
    template_name = 'core/add_attendance.html'
    success_url = '/'
