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