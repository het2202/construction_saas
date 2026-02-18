from django.db import models
from django.utils.timezone import now
from datetime import timedelta

class Company(models.Model):
    name = models.CharField(max_length=255)
    subscription_plan = models.CharField(max_length=100, default="Basic")
    is_active = models.BooleanField(default=True)
    logo = models.ImageField(upload_to='company_logos/', null=True, blank=True)
    subscription_expiry = models.DateField(
        default=now().date() + timedelta(days=30)
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Site(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.company.name}"
