from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Game, GameProgress, UserGameStats
import json
import time

@login_required
def games_hub(request):
    """Game hub showing all available games"""
    games = Game.objects.all()
    user_progress = GameProgress.objects.filter(user=request.user)
    user_game_stats, _ = UserGameStats.objects.get_or_create(user=request.user)
    
    # Group games by type
    games_by_type = {}
    for game in games:
        game_type = game.get_game_type_display()
        if game_type not in games_by_type:
            games_by_type[game_type] = []
        games_by_type[game_type].append(game)
    
    context = {
        'games': games,
        'games_by_type': games_by_type,
        'user_progress': user_progress,
        'user_stats': user_game_stats,
    }
    return render(request, 'games/games_hub.html', context)


@login_required
def play_game(request, game_id):
    """Play a specific game"""
    game = get_object_or_404(Game, id=game_id)
    
    if request.method == 'POST':
        user_answer = request.POST.get('answer', '')
        time_taken = int(request.POST.get('time_taken', 0))
        
        # Check if answer is correct
        is_correct = user_answer.strip().lower() == game.correct_answer.strip().lower()
        points_earned = game.points_reward if is_correct else max(0, game.points_reward // 2)
        
        # Create or update game progress
        progress, created = GameProgress.objects.get_or_create(
            user=request.user,
            game=game,
            defaults={
                'user_answer': user_answer,
                'is_correct': is_correct,
                'points_earned': points_earned,
                'time_taken': time_taken,
            }
        )
        
        if not created:
            progress.user_answer = user_answer
            progress.is_correct = is_correct
            progress.points_earned = points_earned
            progress.time_taken = time_taken
            progress.save()
        
        # Update user stats
        user_stats, _ = UserGameStats.objects.get_or_create(user=request.user)
        user_stats.total_games_played += 1
        user_stats.total_points += points_earned
        if is_correct:
            user_stats.correct_answers += 1
        user_stats.accuracy_percentage = (user_stats.correct_answers / user_stats.total_games_played) * 100
        user_stats.level = (user_stats.total_points // 100) + 1
        user_stats.save()
        
        context = {
            'game': game,
            'user_answer': user_answer,
            'is_correct': is_correct,
            'points_earned': points_earned,
            'user_stats': user_stats,
        }
        return render(request, 'games/game_result.html', context)
    
    # GET request - show the game
    options = []
    if game.options:
        try:
            options = json.loads(game.options)
        except:
            options = game.options.split(',')
    
    # Check if user already played this game
    previous_progress = GameProgress.objects.filter(user=request.user, game=game).first()
    
    context = {
        'game': game,
        'options': options,
        'previous_progress': previous_progress,
        'time_limit': game.time_limit,
    }
    return render(request, 'games/play_game.html', context)


@login_required
def leaderboard(request):
    """Show game leaderboard"""
    stats = UserGameStats.objects.all().order_by('-total_points')[:100]
    user_rank = UserGameStats.objects.filter(total_points__gt=request.user.game_stats.total_points).count() + 1
    
    context = {
        'stats': stats,
        'user_rank': user_rank,
        'user_stats': request.user.game_stats,
    }
    return render(request, 'games/leaderboard.html', context)


@login_required
@require_http_methods(["POST"])
def check_answer(request):
    """AJAX endpoint to check answer"""
    game_id = request.POST.get('game_id')
    user_answer = request.POST.get('answer', '')
    
    game = get_object_or_404(Game, id=game_id)
    is_correct = user_answer.strip().lower() == game.correct_answer.strip().lower()
    
    return JsonResponse({
        'is_correct': is_correct,
        'correct_answer': game.correct_answer,
        'explanation': game.explanation,
    })
