from django.db import models
from coures.models import User
# Create your models here.


class InstructorProfile(models.Model):
    class Type(models.TextChoices):
        Student = 'STUDENT','STUDENT'
        INSTRUCTOR = 'INSTRUCTOR','INSTRUCTOR'
    user = models.OneToOneField(User,related_name ='profile', on_delete = models.CASCADE)
    bio = models.TextField(blank = True , null = True)
    photo = models.ImageField(upload_to='istructor/photo' , blank = True ,null = True)
    contact_email = models.EmailField(blank=True,null=True)
    header = models.CharField(max_length=255,blank=True,null=True)
    account_type = models.CharField(max_length=20,choices=Type.choices,default=Type.Student)

    def __str__(self):
        return self.user.username
    

class SocialMediaAccount(models.Model):
    user = models.OneToOneField(InstructorProfile,on_delete = models.CASCADE , related_name = 'socialmedia')
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    facebook = models.URLField(blank=True)