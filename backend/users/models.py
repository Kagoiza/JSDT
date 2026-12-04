from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user.

    AbstractUser already provides: id, username, password (hashed),
    first_name, last_name, email and date_joined. We only make email
    required and unique.
    """

    email = models.EmailField("email address", unique=True)

    REQUIRED_FIELDS = ["email", "first_name", "last_name", ]

    class Meta:
        ordering = ["-date_joined"]

    def __str__(self):
        return self.username
