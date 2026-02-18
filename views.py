from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Student, Achievement, Category
from .forms import AchievementForm, CategoryForm
# ================= HOME =================
def home(request):
    return render(request, "students/home.html")

def user_signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, "Account created successfully")
            return redirect("login")

    return render(request, "students/signup.html")

# ================= LOGIN =================
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("student_list")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "students/login.html")


# ================= LOGOUT =================
def user_logout(request):
    logout(request)
    return redirect("login")


# ================= DASHBOARD =================
@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})


# ================= ADD STUDENT =================
@login_required
def student_create(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            register_number=request.POST.get("register_number"),
            course=request.POST.get("course"),
            batch=request.POST.get("batch"),
            department=request.POST.get("department"),
            status=request.POST.get("status"),
        )
        return redirect("student_list")

    return render(request, "students/student_form.html")


# ================= STUDENT DETAIL =================
@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/student_detail.html", {"student": student})


# ================= UPDATE STUDENT =================
@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.register_number = request.POST.get("register_number")
        student.course = request.POST.get("course")
        student.batch = request.POST.get("batch")
        student.department = request.POST.get("department")
        student.status = request.POST.get("status")
        student.save()
        return redirect("student_list")

    return render(request, "students/student_form.html", {"student": student})


# ================= DELETE STUDENT =================
@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect("student_list")


# ================= ACHIEVEMENT =================
@login_required
def achievement_create(request, student_id):
    if request.method == "POST":
        form = AchievementForm(request.POST)
        if form.is_valid():
            achievement = form.save(commit=False)
            achievement.student_id = student_id
            achievement.save()
            return redirect("student_detail", pk=student_id)
    else:
        form = AchievementForm()

    return render(request, "students/achievement_form.html", {"form": form})


@login_required
def achievement_update(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)

    if request.method == "POST":
        form = AchievementForm(request.POST, instance=achievement)
        if form.is_valid():
            form.save()
            return redirect("student_detail", pk=achievement.student.id)
    else:
        form = AchievementForm(instance=achievement)

    return render(request, "students/achievement_form.html", {"form": form})


@login_required
def achievement_delete(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    student_id = achievement.student.id
    achievement.delete()
    return redirect("student_detail", pk=student_id)


# ================= CATEGORY =================
@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, "students/category_list.html", {"categories": categories})


@login_required
def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("category_list")
    else:
        form = CategoryForm()

    return render(request, "students/category_form.html", {"form": form})
