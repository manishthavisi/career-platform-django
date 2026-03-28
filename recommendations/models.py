from django.db import models
from django.contrib.auth import get_user_model
from careers.models import CareerPath

User = get_user_model()

class Recommendation(models.Model):
    """Career recommendations for users"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recommendations')
    career_path = models.ForeignKey(CareerPath, on_delete=models.CASCADE)
    match_score = models.FloatField(help_text='Overall match percentage (0-100)')
    skills_match = models.FloatField(default=0.0, help_text='Skills match percentage')
    interests_match = models.FloatField(default=0.0, help_text='Interests match percentage')
    experience_match = models.FloatField(default=0.0, help_text='Experience match percentage')
    recommendation_reason = models.TextField()
    detailed_insights = models.TextField(blank=True, help_text='Detailed insights about this recommendation')
    reference_resources = models.TextField(blank=True, help_text='JSON array of resource links')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-match_score', '-created_at']
        unique_together = ['user', 'career_path']

    def __str__(self):
        return f"{self.user.username} -> {self.career_path.title} ({self.match_score}%)"
