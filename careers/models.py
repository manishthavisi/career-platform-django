from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class CareerPath(models.Model):
    """Career path information and roadmap"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    salary_range = models.CharField(max_length=50, help_text='e.g., $80K-$150K')
    job_outlook = models.CharField(max_length=50, help_text='e.g., Growing, Stable, Declining')
    required_skills = models.TextField(help_text='JSON array of required skills')
    suggested_interests = models.TextField(help_text='JSON array of relevant interests')
    education_required = models.CharField(max_length=255)
    experience_required = models.IntegerField(default=0, help_text='Years of experience required')
    
    # Roadmap phases
    phase_one_title = models.CharField(max_length=255, default='Foundation')
    phase_one_duration = models.CharField(max_length=100, default='0-6 months')
    phase_one_description = models.TextField()
    
    phase_two_title = models.CharField(max_length=255, default='Intermediate')
    phase_two_duration = models.CharField(max_length=100, default='6-12 months')
    phase_two_description = models.TextField()
    
    phase_three_title = models.CharField(max_length=255, default='Advanced')
    phase_three_duration = models.CharField(max_length=100, default='1-2 years')
    phase_three_description = models.TextField()
    
    # Company and resources
    company_examples = models.TextField(help_text='JSON array of companies')
    learning_resources = models.TextField(help_text='JSON array of resources')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title


class CareerProgress(models.Model):
    """Track user progress on a career path"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='career_progress')
    career_path = models.ForeignKey(CareerPath, on_delete=models.CASCADE)
    completed_phases = models.TextField(default='[]', help_text='JSON array of completed phases')
    current_phase = models.IntegerField(default=1)
    progress_percentage = models.IntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'career_path']
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.user.username} - {self.career_path.title}"
