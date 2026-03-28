from django.contrib import admin
from recommendations.models import Recommendation

@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):
    list_display = ('user', 'career_path', 'match_score', 'created_at')
    list_filter = ('match_score', 'created_at')
    search_fields = ('user__username', 'career_path__title')
    readonly_fields = ('created_at', 'updated_at')
