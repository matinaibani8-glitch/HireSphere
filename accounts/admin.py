from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User,JobSeekerProfile,job

# Register your models here.
# admin.site.register(User, UserAdmin)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {'fields': ('role',)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Information', {'fields': ('role',)}),
    )

@admin.register(JobSeekerProfile)
class Jobseekerprofileadmin(admin.ModelAdmin):
    list_display = ('name','phone', 'qualification','gender','created_at',)

@admin.register(job)
class jobadmin(admin.ModelAdmin):
    list_display = ("company","job_title","job_description","salary","location","qualification","skills")