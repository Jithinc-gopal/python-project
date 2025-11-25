from django import forms
from .models import Student

class StudentEditForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['full_name', 'date_of_birth', 'photo']
