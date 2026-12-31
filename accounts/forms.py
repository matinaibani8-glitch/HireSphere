from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User,JobSeekerProfile,job,JobApplication
from companies.models import companies

class signup_form(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role']

class jobseeker_form(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        fields = ['name','phone','profile_image','date_of_birth','gender','address','qualification','skills','experience','resume',]

class jobpost_form(forms.ModelForm):
    class Meta:
        model = job
        fields = ['job_title','job_description','salary','location','qualification','skills']

class updateform(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        exclude = ["user", "created_at", "updated_at"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({
                    "class": "form-select"
                })

            else:
                field.widget.attrs.update({
                    "class": "form-control"
                })

class applyjob_form(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["cover_letter"]

class updatejobform(forms.ModelForm):
    class Meta:
        model = job
        fields = ["job_title", "job_description", "salary", "location", "qualification", "skills"]
        exclude = ["company"]

class updatedcompany(forms.ModelForm):
    class Meta:
        model = companies 
        fields = ['company_name','company_logo','description','email','phone','website','industry','location','founded_year','employees']
