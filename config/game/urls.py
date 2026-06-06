from django.urls import path
from .views import *
urlpatterns = [
    path('home/',home,name='home'),
    path('save-game/',save_game,name='save_game'),
    path('profile/',profile,name='profile'),
    path('history/',history,name='history'),
    path('leaderboard/',leaderboard,name='leaderboard'),
    path('admin-dashboard/',admin_dashboard,name='admin_dashboard'),
    path("admin/delete-user/<int:id>/",admin_delete_user,name="admin_delete_user"),
    path('admin-add-user/',admin_add_user,name='admin_add_user'),
path(
    'admin-edit-user/<int:user_id>/',
    admin_edit_user,
    name='admin_edit_user'
),
]