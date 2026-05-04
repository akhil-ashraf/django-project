from django.contrib import admin
from .models import Skill, Project
from django.contrib.sessions.models import Session

admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(Session)