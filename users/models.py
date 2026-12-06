

from django.db import models


class User(models.Model):
    class Role(models.TextChoices):
        ADMIN = ("admin", "Admin")
        USER = ("user", "User")

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(choices=Role.choices, default=Role.USER)


# Create your models here.
