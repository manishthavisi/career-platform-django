from django.urls import path
from . import views

urlpatterns = [
    path('', views.quiz_center, name='quiz_center'),
    path('<int:quiz_id>/', views.quiz_detail, name='quiz_detail'),
]
