from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Quiz(models.Model):
    """Quiz module containing multiple questions"""
    CATEGORY_CHOICES = [
        ('skills', 'Skills Assessment'),
        ('interests', 'Interest Assessment'),
        ('learning_style', 'Learning Style'),
    ]
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    detailed_information = models.TextField(blank=True, help_text='Detailed information about this quiz')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    reference_links = models.TextField(blank=True, help_text='JSON array of reference links')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['category', 'id']

    def __str__(self):
        return f"{self.title} - {self.get_category_display()}"
    
    def total_questions(self):
        return self.questions.count()
    
    def get_questions(self):
        return self.questions.all().order_by('order')


class Question(models.Model):
    """Individual question within a quiz"""
    QUESTION_TYPE_CHOICES = [
        ('multiple_choice', 'Multiple Choice'),
        ('rating', 'Rating Scale (1-5)'),
        ('text', 'Text Response'),
    ]
    
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPE_CHOICES)
    options = models.TextField(help_text='JSON array of options for multiple choice')
    correct_answer = models.TextField(help_text='Correct answer or expected response', blank=True)
    order = models.IntegerField(default=0)
    weight = models.FloatField(default=1.0, help_text='Weight for scoring')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['quiz', 'order']
        unique_together = ['quiz', 'order']

    def __str__(self):
        return f"{self.quiz.title} - Q{self.order}: {self.question_text[:50]}"


class QuizAttempt(models.Model):
    """Track quiz attempts by users"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    score = models.FloatField(default=0.0)
    total_questions = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-started_at']
        unique_together = ['user', 'quiz']

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} ({self.score}%)"


class QuestionAnswer(models.Model):
    """Track individual question answers within a quiz attempt"""
    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    user_answer = models.TextField()
    is_correct = models.BooleanField(default=False)
    answered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['answered_at']
        unique_together = ['attempt', 'question']

    def __str__(self):
        return f"{self.attempt.user.username} - Q{self.question.order}"
