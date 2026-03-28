from django.contrib import admin
from .models import Game, GameProgress, UserGameStats

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'game_type', 'difficulty', 'points_reward')
    list_filter = ('game_type', 'difficulty')
    search_fields = ('title', 'description')

@admin.register(GameProgress)
class GameProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'game', 'is_correct', 'points_earned', 'played_at')
    list_filter = ('is_correct', 'played_at')
    search_fields = ('user__username', 'game__title')

@admin.register(UserGameStats)
class UserGameStatsAdmin(admin.ModelAdmin):
    list_display = ('user', 'level', 'total_points', 'accuracy_percentage')
    list_filter = ('level',)
    search_fields = ('user__username',)
