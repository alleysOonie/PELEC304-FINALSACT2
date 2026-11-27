from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("enroll/", views.enroll_student, name="enroll_student"),
    path("student/<int:pk>/", views.student_profile, name="student_profile"),
    path("student/<int:pk>/edit/", views.edit_student, name="edit_student"),
]
