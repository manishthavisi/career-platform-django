from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from careers.models import CareerPath, CareerProgress
import json

@login_required(login_url='login')
def career_paths(request):
    careers = CareerPath.objects.all()
    user_progress = CareerProgress.objects.filter(user=request.user)
    
    context = {
        'careers': careers,
        'user_progress': user_progress,
    }
    return render(request, 'careers/career_paths.html', context)


@login_required(login_url='login')
def career_detail(request, career_id):
    career = get_object_or_404(CareerPath, pk=career_id)
    
    # Parse JSON fields
    try:
        required_skills = json.loads(career.required_skills)
    except:
        required_skills = []
    
    try:
        company_examples = json.loads(career.company_examples)
    except:
        company_examples = []
    
    try:
        learning_resources = json.loads(career.learning_resources)
    except:
        learning_resources = []
    
    # Check if user is following this career
    user_progress = CareerProgress.objects.filter(
        user=request.user,
        career_path=career
    ).first()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'start':
            CareerProgress.objects.get_or_create(
                user=request.user,
                career_path=career
            )
            return redirect('career_detail', career_id=career_id)
    
    context = {
        'career': career,
        'required_skills': required_skills,
        'company_examples': company_examples,
        'learning_resources': learning_resources,
        'user_progress': user_progress,
    }
    return render(request, 'careers/career_detail.html', context)


@login_required(login_url='login')
def career_progress(request, career_id):
    career = get_object_or_404(CareerPath, pk=career_id)
    progress = get_object_or_404(CareerProgress, user=request.user, career_path=career)
    
    if request.method == 'POST':
        current_phase = int(request.POST.get('current_phase', 1))
        completed = request.POST.get('completed', 'false').lower() == 'true'
        
        if completed:
            progress.current_phase += 1
            progress.progress_percentage += 33
        else:
            progress.current_phase = current_phase
            progress.progress_percentage = min(100, current_phase * 33)
        
        progress.save()
        return redirect('career_detail', career_id=career_id)
    
    context = {
        'career': career,
        'progress': progress,
    }
    return render(request, 'careers/career_progress.html', context)
