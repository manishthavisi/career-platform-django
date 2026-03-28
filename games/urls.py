from django.urls import path
from . import views

urlpatterns = [
    path('', views.games_hub, name='games_hub'),
    path('play/<int:game_id>/', views.play_game, name='play_game'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('check-answer/', views.check_answer, name='check_answer'),
]
