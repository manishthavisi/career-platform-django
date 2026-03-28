from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from recommendations.models import Recommendation
from careers.models import CareerPath
from quizzes.models import QuizAttempt
import json

def calculate_recommendation_score(user, career):
    """Calculate weighted match score for a career"""
    try:
        user_skills = json.loads(user.skills) if user.skills else []
    except:
        user_skills = []
    
    try:
        user_interests = json.loads(user.interests) if user.interests else []
    except:
        user_interests = []
    
    try:
        career_skills = json.loads(career.required_skills) if career.required_skills else []
    except:
        career_skills = []
    
    try:
        career_interests = json.loads(career.suggested_interests) if career.suggested_interests else []
    except:
        career_interests = []
    
    # Skills match (40%)
    skill_matches = sum(1 for skill in user_skills if skill.lower() in [s.lower() for s in career_skills])
    skills_match = (skill_matches / max(len(career_skills), 1)) * 100 if career_skills else 50
    
    # Interests match (40%)
    interest_matches = sum(1 for interest in user_interests if interest.lower() in [i.lower() for i in career_interests])
    interests_match = (interest_matches / max(len(career_interests), 1)) * 100 if career_interests else 50
    
    # Experience match (20%)
    years_needed = career.experience_required
    user_years = user.experience_years
    experience_match = 100 if user_years >= years_needed else (user_years / max(years_needed, 1)) * 100
    
    # Weighted score
    final_score = (skills_match * 0.4) + (interests_match * 0.4) + (experience_match * 0.2)
    
    return {
        'final_score': round(final_score, 2),
        'skills_match': round(skills_match, 2),
        'interests_match': round(interests_match, 2),
        'experience_match': round(experience_match, 2),
    }


@login_required(login_url='login')
def generate_recommendations(request):
    user = request.user
    careers = CareerPath.objects.all()
    
    recommendations = []
    for career in careers:
        scores = calculate_recommendation_score(user, career)
        
        # Create or update recommendation
        rec, created = Recommendation.objects.update_or_create(
            user=user,
            career_path=career,
            defaults={
                'match_score': scores['final_score'],
                'skills_match': scores['skills_match'],
                'interests_match': scores['interests_match'],
                'experience_match': scores['experience_match'],
                'recommendation_reason': f"Based on your skills, interests, and experience, this path matches {scores['final_score']:.0f}% of what you're looking for.",
            }
        )
        recommendations.append(rec)
    
    # Sort by match score
    recommendations.sort(key=lambda x: x.match_score, reverse=True)
    
    context = {
        'recommendations': recommendations,
    }
    return render(request, 'recommendations/recommendations.html', context)
