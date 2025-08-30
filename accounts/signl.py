from django.http import Http404
from django.contrib.auth.models import Group
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import InstructorProfile

@receiver(post_save, sender=InstructorProfile)
def add_usr_to_group(sender, created, instance, **kwargs):
    if created:
        print(instance.account_type)
        if instance.account_type == 'INSTRUCTOR':
            try:
                group = Group.objects.get(name='IN')
            except Group.DoesNotExist:
                raise Http404("مجموعة المدربين (IN) غير موجودة")
        elif instance.account_type == 'STUDENT':
            try:
                group = Group.objects.get(name='ST')
            except Group.DoesNotExist:
                raise Http404("مجموعة الطلاب (ST) غير موجودة")
        else:
            raise Http404("نوع الحساب غير صالح")
        
        # تحقق إذا كان المستخدم ليس في المجموعة، ثم أضفه
        if not instance.user.groups.filter(name=group.name).exists():
            instance.user.groups.add(group)
            print(f"تم إضافة {instance.user.username} إلى مجموعة {group.name}")
        else:
            print(f"{instance.user.username} موجود بالفعل في مجموعة {group.name}")
