from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Student, CustomUser
from .forms import StudentEditForm

# ----------------------------
#           HOME
# ----------------------------
def home(request):
    return render(request, "home.html")


# ----------------------------
#     STUDENT REGISTRATION
# ----------------------------
def register(request):
    if request.method == "POST":
        full_name = request.POST['full_name']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']

        # Check if student exists
        try:
            student = Student.objects.get(full_name=full_name, email=email)
        except Student.DoesNotExist:
            messages.error(request, "No matching student found in database.")
            return redirect("register")

        # Create CustomUser
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("register")

        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.student = student  # link student
        user.save()

        messages.success(request, "Registration successful! Please login.")
        return redirect("login")

    return render(request, "register.html")




# ----------------------------
#           LOGIN
# ----------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)  # must pass request!

        if user:
            login(request, user)

            if user.is_staff or user.is_superuser:
                return redirect("admin_dashboard")
            elif hasattr(user, 'student') and user.student:
                return redirect("home")  # go to home page after login
            else:
                messages.error(request, "No role assigned to this user.")
                return redirect("login")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")

# ----------------------------
#           LOGOUT
# ----------------------------
@login_required
def logout_view(request):
    logout(request)
    return redirect("login")


# ----------------------------
#       STUDENT DASHBOARD
# ----------------------------
@login_required
def student_home(request):
    return render(request, "student_home.html", {
        "student": request.user.student
    })


@login_required
def edit_profile(request):
    student = request.user.student
    form = StudentEditForm(request.POST or None, request.FILES or None, instance=student)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated!")
            return redirect("student_home")

    return render(request, "edit_profile.html", {"form": form})


# ----------------------------
#        ADMIN PANEL
# ----------------------------
@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect("student_home")

    total_students = Student.objects.count()
    total_courses = Student.objects.values('course').distinct().count()

    # recent students (last 5)
    recent_students = Student.objects.order_by('-id')[:5]
    return render(request, "admin/dashboard.html", {"total": total_students})


@login_required
def add_student(request):
    if not request.user.is_staff:
        return redirect("student_home")

    if request.method == "POST":
        Student.objects.create(
            full_name=request.POST['full_name'],
            email=request.POST['email'],
            roll_no=request.POST['roll_no'],
            course=request.POST['course'],
            year_of_admission=request.POST['year_of_admission'],
            date_of_birth=request.POST['date_of_birth'],
            gender=request.POST['gender'],
            phone_number=request.POST['phone_number'],
            address=request.POST['address']
        )
        messages.success(request, "Student added successfully!")
        return redirect("admin_dashboard")

    return render(request, "admin/add_student.html")



@login_required
def manage_students(request):
    if not request.user.is_staff:
        return redirect("student_home")

    students = Student.objects.all()
    return render(request, "admin/manage_students.html", {"students": students})
