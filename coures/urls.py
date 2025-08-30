from django.urls import path
from django.urls import re_path
from . import views
from django.conf import settings
from django.conf.urls.static import static
app_name = 'coures'
urlpatterns = [
    path('',views.Supject_Courses_List,name='Supject_Courses_List'),
    re_path(r'^coures/(?P<slug>[-\wء-ي]+)/$', views.Coures_detial, name='Coures_detial'),
    path('add_coures/',views.add_course,name='add_coures'),
    re_path(r'^add_module/(?P<slug>[-\w]+)/$', views.add_module, name='add_module'),
    path('module_detial/<int:id>',views.module_detial,name='module_detial'),
    path('add_content/<int:id>/',views.add_content,name='content'),
    re_path(r"^Enrolled_users/(?P<slug>[-\w]+)/$", views.Enrolled_users, name="Enrolled_users"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)