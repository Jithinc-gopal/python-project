from django.contrib import admin
from django.urls import path
from mainapp import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("student/home/", views.student_home, name="student_home"),
    path("student/edit/", views.edit_profile, name="edit_profile"),

    # Admin panel
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("add-student/", views.add_student, name="add_student"),
    path("manage-students/", views.manage_students, name="manage_students"),
]
