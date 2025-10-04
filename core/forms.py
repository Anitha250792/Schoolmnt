from django import forms
from .models import Mark, Attendance

class MarkForm(forms.ModelForm):
    class Meta:
        model = Mark
        fields = ['student', 'exam', 'marks_obtained']

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'course', 'date', 'present']
