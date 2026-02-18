from django.urls import path
from . import views

urlpatterns = [

    # Home
    path("", views.home, name="home"),

    # Auth
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("signup/", views.user_signup, name="signup"),

    # Dashboard
    path("dashboard/", views.student_list, name="student_list"),

    # Student
    path("add/", views.student_create, name="student_create"),
    path("<int:pk>/", views.student_detail, name="student_detail"),
    path("<int:pk>/edit/", views.student_update, name="student_update"),
    path("<int:pk>/delete/", views.student_delete, name="student_delete"),

    # Achievement
    path("achievement/add/<int:student_id>/", views.achievement_create, name="achievement_create"),
    path("achievement/<int:pk>/edit/", views.achievement_update, name="achievement_update"),
    path("achievement/<int:pk>/delete/", views.achievement_delete, name="achievement_delete"),

    # Category
    path("categories/", views.category_list, name="category_list"),
    path("categories/add/", views.category_create, name="category_create"),
]
