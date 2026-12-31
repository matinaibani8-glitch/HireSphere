from django.db import models
from django.contrib.auth.models import AbstractUser
from companies.models import companies
from django.conf import settings
# Create your models here.

class User(AbstractUser):
    class Role(models.TextChoices):
        JOB_SEEKER = 'job_seeker',"Job Seeker"
        RECRUITER = "recruiter","Recruiter"

    email = models.EmailField(unique=True)

    role = models.CharField(max_length=20,choices=Role.choices,default=Role.JOB_SEEKER)

    def __str__(self):
        return self.username

class JobSeekerProfile(models.Model):
    user = models.OneToOneField(
    User,
    on_delete=models.CASCADE,
    related_name='jobseeker_profile',
    null=True,
    blank=True,
)
    class Gender(models.TextChoices):
        MALE = "male","Male"
        FEMALE = "female","Female"
        OTHER = "other","Other"
    created_at = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    profile_image = models.ImageField()
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10,choices=Gender.choices)
    address = models.TextField()
    qualification = models.CharField(max_length=20)
    skills = models.CharField(max_length=50)
    experience = models.CharField(max_length=50)
    resume = models.FileField(upload_to="Resume")
    updated_at = models.DateTimeField(auto_now=True)

class job(models.Model):
    company = models.ForeignKey(companies,on_delete=models.CASCADE)
    job_title = models.CharField(max_length=150)
    job_description = models.TextField()
    salary = models.CharField(max_length=50)
    location = models.CharField(max_length=150)
    qualification = models.CharField(max_length=150)
    skills = models.TextField()

class JobApplication(models.Model):
    applicant = models.ForeignKey(JobSeekerProfile,on_delete=models.CASCADE)
    job = models.ForeignKey(job,on_delete=models.CASCADE)
    cover_letter = models.TextField(blank=True,null=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20,default="Pending")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['applicant', 'job'],name='unique_job_application')
        ]
