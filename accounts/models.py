from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator

class CustomUser(AbstractUser):
    class Gender(models.TextChoices):
        PREFER_NOT = "PREFER_NOT", "Prefer not to say"
        MALE = "MALE", "Male"
        FEMALE = "FEMALE", "Female"
        OTHER = "OTHER", "Other"

    age = models.PositiveSmallIntegerField(
        null=True, blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(120)],
    )
    phone_number = models.CharField(
        max_length=15, null=True, blank=True,
        validators=[RegexValidator(r"^\+?\d{10,15}$", "Enter a valid phone number.")],
    )
    gender = models.CharField(max_length=20, choices=Gender.choices, default=Gender.PREFER_NOT)

    groups = models.ManyToManyField(
        "auth.Group",
        blank=True,
        related_name="customuser_set",
        related_query_name="customuser",
    )
    user_permissions = models.ManyToManyField(
        "auth.Permission",
        blank=True,
        related_name="customuser_set",
        related_query_name="customuser",
    )
