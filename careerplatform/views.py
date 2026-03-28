from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from quizzes.models import Quiz, QuizAttempt
from games.models import Game, GameProgress
from careers.models import CareerProgress

@login_required(login_url='login')
def dashboard(request):
    user = request.user
    
    # Quiz statistics
    total_quizzes = Quiz.objects.count()
    completed_quizzes = QuizAttempt.objects.filter(user=user).values('quiz').distinct().count()
    
    # Game statistics
    total_games = Game.objects.count()
    completed_games = GameProgress.objects.filter(user=user).values('game').distinct().count()
    
    # Career progress
    career_progresses = CareerProgress.objects.filter(user=user).select_related('career_path')
    
    # Recent quiz attempts
    recent_attempts = QuizAttempt.objects.filter(user=user).select_related('quiz').order_by('-completed_at')[:5]
    
    # Recent game attempts
    recent_game_attempts = GameProgress.objects.filter(user=user).select_related('game').order_by('-played_at')[:5]
    
    context = {
        'user': user,
        'total_quizzes': total_quizzes,
        'completed_quizzes': completed_quizzes,
        'total_games': total_games,
        'completed_games': completed_games,
        'career_progresses': career_progresses,
        'recent_attempts': recent_attempts,
        'recent_game_attempts': recent_game_attempts,
    }
    return render(request, 'dashboard.html', context)

def home(request):
    if request.user.is_authenticated:
        return render(request, 'index.html')
    return render(request, 'index.html')
