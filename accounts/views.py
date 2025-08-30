from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from coures.models import User
from django.contrib.auth import login,authenticate,logout
from .models import InstructorProfile
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

@csrf_exempt
def Sign_up(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        account_type = request.POST.get('account_type')

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                ms = messages.error(request,"تحقق من كلمة المرور")
                #return redirect('Sign_up')
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
            )
            user.save()
            InstructorProfile.objects.create(user = user , account_type = account_type)
            login(request,user)
            messages.success(request, 'تم إنشاء الحساب بنجاح')
            return redirect('accounts:profile')
    return render(request,'account/Sign_up.html')




def Sign_in(reqest):
    
    if reqest.method == 'POST':
        username = reqest.POST.get('username')
        password = reqest.POST.get('password')

        user = authenticate(username=username,password=password)
        
        if user is not None:

            login(reqest,user)
            return redirect('accounts:profile')
    
    return render(reqest,'account/Sign_in.html')


def Sign_out(request):
    
    logout(request)
    return redirect('coures:Supject_Courses_List')



def profile(request):
    profile = get_object_or_404(InstructorProfile,user=request.user)

    return render(request,'account/view_profile.html',{'profile':profile})



def Edite_profile(request):
    profile = get_object_or_404(InstructorProfile,user=request.user)

    if request.method == "POST":
        profile.bio = request.POST.get('bio')
        profile.contact_email = request.POST.get('email')
        profile.header = request.POST.get('header')
        if 'photo'in request.FILES:
            profile.photo = request.FILES['photo']
        profile.save()
        return redirect('accounts:profile')
    return render(request,'account/Edite_profile.html')