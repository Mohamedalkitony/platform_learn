from django.contrib import admin
from .models import InstructorProfile
from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import GroupAdmin

# Register your models here.

@admin.register(InstructorProfile)
class InstructorProfileAdmin(admin.ModelAdmin):
    pass