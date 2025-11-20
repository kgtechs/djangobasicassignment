from django.urls import path

from . import views

urlpatterns = [
    path('courses/', views.course_details, name='course-details'),
    path('trainers/', views.trainer_details, name='trainer-details'),
    path('students/', views.student_details, name='student-details'),
]