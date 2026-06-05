from django.urls import path
from .views import StudentListCreateView, StudentDetailView
from . import views

urlpatterns = [
    path("students/", StudentListCreateView.as_view(), name="student-list-create"),
    path("students/<int:pk>/", StudentDetailView.as_view(), name="student-detail"),
    path("login/", views.login_view, name="login"),  # ✅ just "login/", not "api/login/"
]