from django.db import models
from company.models import Company, Site
from accounts.models import User


class Material(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    site = models.ForeignKey(Site, on_delete=models.CASCADE)

    name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    unit = models.CharField(max_length=50)

    current_stock = models.FloatField(default=0)
    minimum_stock_level = models.FloatField(default=0)
    cost_per_unit = models.FloatField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.site.name})"


class MaterialRequest(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    site = models.ForeignKey(Site, on_delete=models.CASCADE)
    material = models.ForeignKey(Material, on_delete=models.CASCADE)

    requested_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='material_requests'
    )

    quantity_requested = models.FloatField()
    quantity_approved = models.FloatField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    approved_by = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='approved_material_requests'
    )

    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.material.name} - {self.status}"


class StockTransaction(models.Model):
    TRANSACTION_TYPE = (
        ('addition', 'Addition'),
        ('deduction', 'Deduction'),
    )

    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    material = models.ForeignKey(Material, on_delete=models.CASCADE)

    quantity_change = models.FloatField()
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE)

    reference_request = models.ForeignKey(
        MaterialRequest,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    performed_by = models.ForeignKey(User, on_delete=models.CASCADE)

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.material.name} - {self.transaction_type} - {self.quantity_change}"
class ActivityLog(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.action}"
