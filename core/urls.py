from django.urls import path
from .views import DashboardView, StudentDetailView, MarkCreateView, AttendanceCreateView

app_name = 'core'

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('student/<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('mark/add/', MarkCreateView.as_view(), name='add_mark'),
    path('attendance/add/', AttendanceCreateView.as_view(), name='add_attendance'),
]
