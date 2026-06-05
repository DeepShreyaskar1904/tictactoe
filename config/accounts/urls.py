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
]