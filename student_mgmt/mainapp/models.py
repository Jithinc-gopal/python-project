from django.db import models
from django.contrib.auth.models import AbstractUser

class Student(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    roll_no = models.CharField(max_length=50, unique=True)
    course = models.CharField(max_length=100)
    year_of_admission = models.IntegerField()
    date_of_birth = models.DateField()

    # NEW FIELDS
    gender = models.CharField(max_length=10, choices=[
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other")
    ])
    phone_number = models.CharField(max_length=15)
    address = models.TextField()

    photo = models.ImageField(upload_to="students/", blank=True)

    def __str__(self):
        return self.full_name


class CustomUser(AbstractUser):
    student = models.OneToOneField(
        Student,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
