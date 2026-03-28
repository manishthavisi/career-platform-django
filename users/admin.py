from django.contrib import admin
from users.models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'experience_years')
    search_fields = ('username', 'email', 'first_name')
    fieldsets = (
        ('Personal Info', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Career Info', {'fields': ('skills', 'interests', 'experience_years', 'bio')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
