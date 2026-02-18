from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    register_number = models.CharField(max_length=50)
    course = models.CharField(max_length=50)
    batch = models.CharField(max_length=20)
    department = models.CharField(max_length=50)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    profile_picture = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Achievement(models.Model):

    STATUS_CHOICES = [
        ("Completed", "Completed"),
        ("Incomplete", "Incomplete"),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="achievements")
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Incomplete")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
