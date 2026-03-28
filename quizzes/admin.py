from django.contrib import admin
from quizzes.models import Quiz, Question, QuizAttempt, QuestionAnswer

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ('order', 'question_text', 'question_type', 'options', 'correct_answer')

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'total_questions', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'description')
    inlines = [QuestionInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'order', 'question_text', 'question_type')
    list_filter = ('question_type', 'quiz')
    search_fields = ('question_text',)
    ordering = ('quiz', 'order')

class QuestionAnswerInline(admin.TabularInline):
    model = QuestionAnswer
    extra = 0
    readonly_fields = ('question', 'user_answer', 'is_correct', 'answered_at')

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'correct_answers', 'total_questions', 'is_completed', 'started_at')
    list_filter = ('is_completed', 'quiz', 'started_at')
    search_fields = ('user__username', 'quiz__title')
    inlines = [QuestionAnswerInline]
    readonly_fields = ('started_at', 'completed_at')

@admin.register(QuestionAnswer)
class QuestionAnswerAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'question', 'user_answer', 'is_correct', 'answered_at')
    list_filter = ('is_correct', 'answered_at')
    search_fields = ('attempt__user__username', 'question__question_text')
