from django.shortcuts import render, redirect

# Main landing page
def home_view(request):
    return render(request, 'lms/home.html')

# Central Gateway Choose Portal Page
def login_view(request):
    return render(request, 'lms/login.html')

# 1. Student LMS Portal Login Credentials Page
def student_login_page(request):
    return render(request, 'lms/student_login.html')

# 2. Student LMS Responsive Dashboard
def student_dashboard(request):
    return render(request, 'lms/student_dashboard.html')

def teacher_login_page(request):
    return render(request, 'lms/teacher_login.html')

# 2. Teacher LMS Comprehensive Action Dashboard
def teacher_dashboard(request):
    return render(request, 'lms/teacher_dashboard.html')

def admin_login_page(request):
    return render(request, 'lms/admin_login.html')

# 2. Central Admin Control Dashboard
def admin_dashboard(request):
    return render(request, 'lms/admin_dashboard.html')