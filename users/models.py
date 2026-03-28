from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator

class User(AbstractUser):
    """Extended User model with career-related fields"""
    skills = models.TextField(default='[]', help_text='JSON list of user skills')
    interests = models.TextField(default='[]', help_text='JSON list of user interests')
    experience_years = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    quiz_scores = models.TextField(default='[]', help_text='JSON array of quiz attempts')
    recommended_paths = models.TextField(default='[]', help_text='JSON array of recommended career paths')
    bio = models.TextField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='profiles/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.get_full_name() or self.username
