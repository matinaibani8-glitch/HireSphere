from django.contrib import admin
from .models import companies
# Register your models here.
@admin.register(companies)
class companiesadmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "company_logo",
        "description"
    )