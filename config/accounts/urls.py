# from django.urls import path
# from .views import *
#
# urlpatterns = [
#     path('',register,name='register'),
#     path('verify/',verify_otp,name='verify'),
#
# ]
from django.urls import path
from .views import *
urlpatterns = [
    path('',register,name='register'),
    path('verify/',verify_otp,name='verify'),
    path('login/', user_login, name='login'),
    path('logout/',user_logout,name='logout'),
    path('edit-profile/',edit_profile,name='edit_profile'),
    path('change-password/',change_password,name='change_password'),
    path('forgot-password/',forgot_password,name='forgot_password'),
    path('verify-reset-otp/',verify_reset_otp,name='verify_reset_otp'),
    path('reset-password/',reset_password,name='reset_password'),
]