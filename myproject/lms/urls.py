from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    
    # Student Routes
    path('lms/student/login/', views.student_login_page, name='student_login_page'),
    path('lms/student/dashboard/', views.student_dashboard, name='student_lms'),
    
    # Teacher Routes
    path('lms/teacher/login/', views.teacher_login_page, name='teacher_login_page'),
    path('lms/teacher/dashboard/', views.teacher_dashboard, name='teacher_lms'),
    
    # Admin Auth & Dashboard Routes
    path('lms/admin/login/', views.admin_login_page, name='admin_login_page'),
    path('lms/admin/dashboard/', views.admin_dashboard, name='admin_lms'),
]