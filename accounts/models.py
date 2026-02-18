from django.contrib.auth.models import AbstractUser
from django.db import models
from company.models import Company


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('engineer', 'Engineer'),
        ('labour', 'Labour'),
    )

    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='labour')
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.username
