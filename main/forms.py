from django import forms
from .models import Skill, Project

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description']

        