from django import forms
from .models import JobseekerProject


class ProfileForm(forms.ModelForm):
    class Meta:
        model = JobseekerProject
        fields = ['name', 'qulification', 'hobbies', 'skills', 'address', 'profile_photo']
        labels = {
            'qulification': 'Qualification',
        }