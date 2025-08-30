from django.contrib import admin
from .models import Supject,Coureses,Module,Contant
from django.contrib.contenttypes.admin import GenericTabularInline
# Register your models here.



class Moduleinline(admin.StackedInline):
    model = Module
    
@admin.register(Coureses)
class Coures(admin.ModelAdmin):
    list_display = ['owner','supject','title','slug','overveiw','status','get_students']
    prepopulated_fields = {'slug':("title",)}
    inlines = [Moduleinline]
    def get_students(self, obj):
        return ", ".join([student.username for student in obj.Enrolled_users.all()])
    get_students.short_description = "Enrolled_users"


@admin.register(Supject)
class supject(admin.ModelAdmin):
    list_display = ['title','slug']
    prepopulated_fields = {'slug':("title",)}


@admin.register(Contant)
class Contantadmin(admin.ModelAdmin):
    fields = ['module','title','text','images','video','file']

