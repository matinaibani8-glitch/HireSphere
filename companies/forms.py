from django import forms
from .models import companies

class companyform(forms.ModelForm):
    class Meta:
        model = companies
        fields = "__all__"