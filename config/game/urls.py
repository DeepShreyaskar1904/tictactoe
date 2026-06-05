from django.urls import path
from .views import *
urlpatterns = [
    path('home/',home,name='home'),
    path('save-game/',save_game,name='save_game'),
    path('profile/',profile,name='profile'),
    path('history/',history,name='history'),
    path('leaderboard/',leaderboard,name='leaderboard'),
]