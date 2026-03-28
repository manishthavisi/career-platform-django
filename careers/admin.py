from django.contrib import admin
from careers.models import CareerPath, CareerProgress

@admin.register(CareerPath)
class CareerPathAdmin(admin.ModelAdmin):
    list_display = ('title', 'salary_range', 'job_outlook')
    search_fields = ('title', 'description')

@admin.register(CareerProgress)
class CareerProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'career_path', 'current_phase', 'progress_percentage')
    list_filter = ('current_phase',)
    search_fields = ('user__username', 'career_path__title')
