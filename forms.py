from django import forms
from .models import Achievement, Category


class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        exclude = ("student",)


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"
