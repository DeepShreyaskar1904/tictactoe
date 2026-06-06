# from django.shortcuts import render
# from django.contrib.auth.decorators import login_required
# import json
# from django.http import JsonResponse
# from .models import GameHistory
# from django.db.models import Count
# from django.db.models import Q
# @login_required
# def home(request):
#
#     return render(
#         request,
#         'game/home.html'
#     )
# @login_required
# def save_game(request):
#
#     if request.method == "POST":
#
#         data = json.loads(
#             request.body
#         )
#
#         GameHistory.objects.create(
#
#             user=request.user,
#
#             mode=data["mode"],
#
#             result=data["result"]
#
#         )
#
#         return JsonResponse({
#
#             "status": "success"
#
#         })
#
#     return JsonResponse({
#
#         "status": "error"
#
#     })
# @login_required
# def profile(request):
#
#     total_games = GameHistory.objects.filter(
#         user=request.user
#     ).count()
#
#     wins = GameHistory.objects.filter(
#         user=request.user,
#         result="WIN"
#     ).count()
#
#     losses = GameHistory.objects.filter(
#         user=request.user,
#         result="LOSS"
#     ).count()
#
#     draws = GameHistory.objects.filter(
#         user=request.user,
#         result="DRAW"
#     ).count()
#     win_rate = 0
#
#     if total_games > 0:
#         win_rate = round(
#
#             (wins / total_games) * 100,
#
#             2
#
#         )
#     context = {
#
#         "total_games": total_games,
#
#         "wins": wins,
#
#         "losses": losses,
#
#         "draws": draws,
#         "win_rate": win_rate
#
#     }
#
#     return render(
#         request,
#         "game/profile.html",
#         context
#     )
# @login_required
# def history(request):
#
#     games = GameHistory.objects.filter(
#         user=request.user
#     ).order_by(
#         '-played_at'
#     )
#
#     return render(
#
#         request,
#
#         'game/history.html',
#
#         {
#
#             'games': games
#
#         }
#
#     )
# from django.db.models import Count
#
# @login_required
# def leaderboard(request):
#
#     leaderboard_data = (
#
#         GameHistory.objects
#
#         .filter(result='WIN')
#
#         .values(
#             'user__username'
#         )
#
#         .annotate(
#             wins=Count('id')
#         )
#
#         .order_by('-wins')
#
#     )
#
#     return render(
#
#         request,
#
#         'game/leaderboard.html',
#
#         {
#
#             'leaders': leaderboard_data
#
#         }
#
#     )
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Count
from .models import GameHistory
import json


# ==========================
# HOME
# ==========================

@login_required
def home(request):

    return render(
        request,
        'game/home.html'
    )


# ==========================
# SAVE GAME
# ==========================

@login_required
def save_game(request):

    if request.method == "POST":

        data = json.loads(request.body)

        GameHistory.objects.create(
            user=request.user,
            mode=data["mode"],
            result=data["result"]
        )

        return JsonResponse({
            "status": "success"
        })

    return JsonResponse({
        "status": "error"
    })


# ==========================
# PROFILE
# ==========================

@login_required
def profile(request):

    total_games = GameHistory.objects.filter(
        user=request.user
    ).count()

    wins = GameHistory.objects.filter(
        user=request.user,
        result="WIN"
    ).count()

    losses = GameHistory.objects.filter(
        user=request.user,
        result="LOSS"
    ).count()

    draws = GameHistory.objects.filter(
        user=request.user,
        result="DRAW"
    ).count()

    win_rate = 0

    if total_games > 0:

        win_rate = round(
            (wins / total_games) * 100,
            2
        )

    context = {

        "total_games": total_games,

        "wins": wins,

        "losses": losses,

        "draws": draws,

        "win_rate": win_rate

    }

    return render(
        request,
        "game/profile.html",
        context
    )


# ==========================
# HISTORY
# ==========================

@login_required
def history(request):

    games = GameHistory.objects.filter(
        user=request.user
    ).order_by(
        "-played_at"
    )

    return render(

        request,

        "game/history.html",

        {

            "games": games

        }

    )


# ==========================
# LEADERBOARD
# ==========================

@login_required
def leaderboard(request):

    leaders = (

        GameHistory.objects

        .filter(result="WIN")

        .values(
            "user__username"
        )

        .annotate(
            wins=Count("id")
        )

        .order_by("-wins")

    )

    return render(

        request,

        "game/leaderboard.html",

        {

            "leaders": leaders

        }

    )
from django.contrib.auth.models import User
from .models import GameHistory
from django.contrib.admin.views.decorators import staff_member_required


@staff_member_required
def admin_dashboard(request):

    context = {

        "total_users": User.objects.count(),

        "total_games": GameHistory.objects.count(),

        "total_wins": GameHistory.objects.filter(
            result="WIN"
        ).count(),

        "total_losses": GameHistory.objects.filter(
            result="LOSS"
        ).count(),

        "total_draws": GameHistory.objects.filter(
            result="DRAW"
        ).count(),

        "users": User.objects.all().order_by("-id"),

        "games": GameHistory.objects.select_related(
            "user"
        ).order_by("-id")[:10]

    }

    return render(
        request,
        "admin_panel/dashboard.html",
        context
    )
@staff_member_required
def admin_users(request):

    users = User.objects.all()

    return render(
        request,
        "admin_panel/users.html",
        {
            "users": users
        }
    )
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404


@staff_member_required
def admin_delete_user(request, id):

    user = get_object_or_404(
        User,
        id=id
    )

    # Superuser delete na thai shake

    if user.is_superuser:

        messages.error(
            request,
            "Superuser cannot be deleted."
        )

        return redirect(
            'admin_dashboard'
        )

    # Potani account delete na kari shake

    if user == request.user:

        messages.error(
            request,
            "You cannot delete yourself."
        )

        return redirect(
            'admin_dashboard'
        )

    user.delete()

    messages.success(
        request,
        "User deleted successfully."
    )

    return redirect(
        'admin_dashboard'
    )
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect


@staff_member_required
def admin_add_user(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists"
            )

            return redirect(
                "admin_add_user"
            )

        if User.objects.filter(email=email).exists():

            messages.error(
                request,
                "Email already exists"
            )

            return redirect(
                "admin_add_user"
            )

        User.objects.create_user(

            username=username,
            email=email,
            password=password

        )

        messages.success(
            request,
            "User Created Successfully"
        )

        return redirect(
            "admin_dashboard"
        )

    return render(
        request,
        "admin_panel/add_user.html"
    )
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages


@staff_member_required
def admin_edit_user(request, user_id):

    user = get_object_or_404(
        User,
        id=user_id
    )

    if request.method == "POST":

        username = request.POST.get(
            "username"
        )

        email = request.POST.get(
            "email"
        )

        is_staff = request.POST.get(
            "is_staff"
        )

        if User.objects.exclude(
            id=user.id
        ).filter(
            username=username
        ).exists():

            messages.error(
                request,
                "Username already exists"
            )

            return redirect(
                "admin_edit_user",
                user_id=user.id
            )

        if User.objects.exclude(
            id=user.id
        ).filter(
            email=email
        ).exists():

            messages.error(
                request,
                "Email already exists"
            )

            return redirect(
                "admin_edit_user",
                user_id=user.id
            )

        user.username = username
        user.email = email

        user.is_staff = (
            True if is_staff else False
        )

        user.save()

        messages.success(
            request,
            "User Updated Successfully"
        )

        return redirect(
            "admin_dashboard"
        )

    return render(
        request,
        "admin_panel/edit_user.html",
        {
            "user_obj": user
        }
    )