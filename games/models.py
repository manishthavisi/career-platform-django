from django.db import models
from django.contrib.auth import get_user_model
import json

User = get_user_model()

class Game(models.Model):
    """Interactive coding game"""
    GAME_TYPE_CHOICES = [
        ('code_snippet', 'Code Snippet Guess'),
        ('syntax_error', 'Syntax Error Finder'),
        ('variable_naming', 'Variable Naming Challenge'),
        ('algorithm_puzzle', 'Algorithm Puzzle'),
        ('html_matching', 'HTML/CSS Matching'),
        ('logic_puzzle', 'Logic Puzzle'),
    ]
    
    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    game_type = models.CharField(max_length=20, choices=GAME_TYPE_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    
    # Game content (JSON)
    question = models.TextField(help_text='Main question or scenario')
    options = models.TextField(help_text='JSON array of options', blank=True)
    correct_answer = models.TextField(help_text='Correct answer')
    code_snippet = models.TextField(help_text='Code to display', blank=True)
    explanation = models.TextField(help_text='Explanation of the answer')
    detailed_information = models.TextField(blank=True, help_text='Detailed learning information')
    reference_links = models.TextField(blank=True, help_text='JSON array of reference links')
    
    points_reward = models.IntegerField(default=10)
    time_limit = models.IntegerField(default=60, help_text='Time limit in seconds')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['difficulty', 'game_type']

    def __str__(self):
        return f"{self.title} ({self.get_game_type_display()})"


class GameProgress(models.Model):
    """Track user game progress"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='game_progress')
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    user_answer = models.TextField()
    is_correct = models.BooleanField(default=False)
    points_earned = models.IntegerField(default=0)
    time_taken = models.IntegerField(help_text='Time taken in seconds')
    played_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-played_at']
        unique_together = ['user', 'game']

    def __str__(self):
        return f"{self.user.username} - {self.game.title}"


class UserGameStats(models.Model):
    """Overall game statistics for users"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='game_stats')
    total_games_played = models.IntegerField(default=0)
    total_points = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    accuracy_percentage = models.FloatField(default=0.0)
    level = models.IntegerField(default=1)
    
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Level {self.level}"
