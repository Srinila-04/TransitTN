from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ("admin", "Admin"),
        ("driver", "Driver"),
        ("passenger", "Passenger"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="passenger"
    )

    phone = models.CharField(max_length=15, blank=True)
    email = models.EmailField(unique=True)