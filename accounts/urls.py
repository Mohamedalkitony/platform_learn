from django.urls import path
from . import views

app_name = 'accounts'
urlpatterns = [
    path('sign_up',views.Sign_up,name='Sign_up'),
    path('sign_in',views.Sign_in,name='Sign_in'),
    path('Sign_out',views.Sign_out,name='Sign_out'),
    path('profile',views.profile,name='profile'),
    path('Edite_View',views.Edite_profile,name='Edite_profile'),
]