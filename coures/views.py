from django.shortcuts import render,get_object_or_404,redirect
from .models import Supject,Coureses,Module,Contant
from django.contrib.auth.decorators import login_required,permission_required
from django.utils.text import slugify
from django.contrib import messages
# Create your views here.


def Supject_Courses_List(request):
    subjects = Supject.objects.prefetch_related('subject').all()

    return render(request,'coures\Supject_Courses_List.html',{'subjects': subjects})


def Coures_detial(request,slug):
    coures = get_object_or_404(Coureses,slug=slug)
    return render(request,'coures\Coures_detial.html',{'coures':coures})


@login_required
@permission_required('coures.can_add_coureses', raise_exception=True)
def add_course(request):
    subjects = Supject.objects.all()
    course_status_choices = Coureses.Status.choices

    if request.method == 'POST':
        owner = request.user
        subject_id = request.POST.get('category')
        subject = Supject.objects.get(id=subject_id)
        title = request.POST.get('title')
        overveiw = request.POST.get('overview')
        status = request.POST.get('status')
        slug = request.POST.get('slug')
        
        if not slug :
            slug = slugify(title,allow_unicode=True)
        course = Coureses.objects.create(
            owner=owner,
            supject=subject,
            title=title,
            overveiw=overveiw,
            status=status,
            slug = slug,
        )
        return redirect('coures:Supject_Courses_List')  # تأكد من أن المسار مطابق في `urls.py`

    return render(request, 'coures/add_coures.html', {'subjects': subjects, 'course_status_choices': course_status_choices})



@login_required
@permission_required('coures.can_add_coureses', raise_exception=True)
def add_module(request,slug):
    course = get_object_or_404(Coureses,slug=slug)
    
    if request.method == 'POST':

        title = request.POST.get('title')
        overview = request.POST.get('overview')

        module = Module.objects.create(
            coures = course,
            title = title,
            overview = overview,
        )

        module.save()
        return redirect('coures:Coures_detial',slug=slug)
    return render(request,'coures/add_module.html')



def module_detial(request,id):
    contents = Contant.objects.filter(module=id)
    module = Module.objects.get(pk=id)
    coures = module.coures
    owner = coures.owner
    return render(request,'coures/module_detial.html',{'contents':contents,'module':module,'owner':owner})


@login_required
#@permission_required('coures.can_add_contant', raise_exception=True)
def add_content(request,id):
    if request.method == 'POST' and request.FILES:
        title = request.POST.get('title')
        text = request.POST.get('text')
        images = request.FILES.get('image')
        video = request.FILES.get('video')
        file = request.FILES.get('file') # إذا كنت عايز ترفع ملف

        try:
            module = get_object_or_404(Module,pk=id)  # استخدام get_object_or_404
            Contant.objects.create(
                title=title,
                text=text,
                images=images ,
                video=video,
                file=file,
                module=module,  # هنا لازم تروح للـ object نفسه
            )
            return redirect('coures:module_detial',module.id)
        except Module.DoesNotExist:
            # لو ما لقيتش الموديل، ممكن تعرض رسالة أو شيء
            return render(request, "coures/add_content.html", {"error": "Module not found"})
    return render(request, "coures/add_content.html")



def Enrolled_users(request,slug):
    if request.method == 'POST':
        try:
            course = Coureses.objects.get(slug = slug)
            course.Enrolled_users.add(request.user)
            messages.success(request,"تمت اضافتك للمتابعين بنجاح")
        except Exception as e:
            print("الكورس غير متوفر الان")
            messages("الكورس غير متوفر الان")
        return redirect('coures:Coures_detial',slug=slug)
    else:
        return redirect('coures:Coures_detial',slug=slug)