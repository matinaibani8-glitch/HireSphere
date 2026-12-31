from django.db import models
from django.conf import settings
# Create your models here.
class companies(models.Model):
    recruiter = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="company",
        null=True,
        blank=True
    )

    company_name = models.CharField(max_length=150)
    company_logo = models.ImageField(
        upload_to="company_logos/",
        blank=True,
        null=True
    )
    description = models.TextField()

    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    industry = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=150, blank=True, null=True)
    founded_year = models.PositiveIntegerField(blank=True, null=True)
    employees = models.CharField(max_length=50, blank=True, null=True)