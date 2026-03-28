from django.urls import path
from . import views

urlpatterns = [
    path('', views.career_paths, name='career_paths'),
    path('<int:career_id>/', views.career_detail, name='career_detail'),
    path('<int:career_id>/progress/', views.career_progress, name='career_progress'),
]
