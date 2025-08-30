from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.utils.text import slugify
# Create your models here.




class Supject(models.Model):
    title = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255)

    class Meta:
        ordering  = ['title']

    def __str__(self):
        return self.title


class Coureses(models.Model):
    class Status(models.TextChoices):
        AvAILABLE = 'AV' , 'Available'
        DEREFT = 'DF' , 'Dereft' 
    owner = models.ForeignKey(User, related_name = 'created' , on_delete = models.CASCADE)
    supject = models.ForeignKey(Supject , related_name = 'subject' , on_delete = models.CASCADE)
    title = models.CharField(max_length = 255)
    slug = models.SlugField(unique=True, blank=True, allow_unicode=True)
    overveiw = models.TextField(max_length=500)
    created_dt = models.DateTimeField(auto_now_add = True)
    status = models.CharField(max_length=2, choices=Status, default=Status.AvAILABLE)
    Enrolled_users = models.ManyToManyField(User,related_name="courses_joined",blank=True) 


    def save(self,*args ,**kwargs):
        
        if not self.slug:
            self.slug = slugify(self.title,allow_unicode=True)
        super().save(*args,**kwargs)

    class Meta:
        ordering = ['-created_dt']
        permissions = [
            ("can_add_coureses", "Can add courses"),
            ]

    def __str__(self):
        return self.title


class Module(models.Model):
    coures = models.ForeignKey(Coureses , related_name = 'module', on_delete= models.CASCADE)
    title = models.CharField(max_length=255)
    overview =  models.CharField(max_length= 400 ,  blank=True)
    created_dt  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_dt']

    def __str__(self):
        return self.title
    


class Contant(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    images = models.FileField(upload_to='Images')
    video = models.FileField(upload_to='Video')
    file = models.FileField(upload_to='file')
    module = models.ForeignKey(Module,related_name='content',on_delete=models.CASCADE,default=1)
    created_dt = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title