from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.db import IntegrityError
from django.http import HttpResponse
from users.models import User
import json
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime

@require_http_methods(["GET", "POST"])
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        first_name = request.POST.get('first_name', '')
        
        if password != password_confirm:
            return render(request, 'users/register.html', {'error': 'Passwords do not match'})
        
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name
            )
            login(request, user)
            return redirect('dashboard')
        except IntegrityError:
            return render(request, 'users/register.html', {'error': 'Username or email already exists'})
    
    return render(request, 'users/register.html')


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'users/login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'users/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def profile(request):
    user = request.user
    
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.bio = request.POST.get('bio', user.bio)
        user.experience_years = int(request.POST.get('experience_years', user.experience_years))
        
        # Handle skills and interests
        skills = request.POST.get('skills', '[]')
        interests = request.POST.get('interests', '[]')
        
        try:
            user.skills = json.dumps(json.loads(skills))
            user.interests = json.dumps(json.loads(interests))
        except json.JSONDecodeError:
            pass
        
        # Handle profile image
        if 'profile_image' in request.FILES:
            user.profile_image = request.FILES['profile_image']
        
        user.save()
        return render(request, 'users/profile.html', {'user': user, 'message': 'Profile updated successfully'})
    
    try:
        skills = json.loads(user.skills)
    except:
        skills = []
    
    try:
        interests = json.loads(user.interests)
    except:
        interests = []
    
    # Get user progress statistics
    from quizzes.models import Quiz, QuizAttempt
    from games.models import Game, GameProgress
    from careers.models import CareerProgress
    
    total_quizzes = Quiz.objects.count()
    completed_quizzes = QuizAttempt.objects.filter(user=user).values('quiz').distinct().count()
    
    total_games = Game.objects.count()
    completed_games = GameProgress.objects.filter(user=user).values('game').distinct().count()
    
    career_progresses = CareerProgress.objects.filter(user=user).select_related('career_path')
    
    context = {
        'user': user,
        'skills': skills,
        'interests': interests,
        'total_quizzes': total_quizzes,
        'completed_quizzes': completed_quizzes,
        'total_games': total_games,
        'completed_games': completed_games,
        'career_progresses': career_progresses,
    }
    return render(request, 'users/profile.html', context)


@login_required(login_url='login')
def export_resume(request):
    """Generate and download user resume as PDF"""
    user = request.user
    
    # Create PDF buffer
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Container for PDF elements
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#FF9500'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#FF6B35'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold',
        borderPadding=5,
        borderColor=colors.HexColor('#FF9500'),
        borderWidth=1,
        borderRadius=3
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        leading=12
    )
    
    # Header with name
    name = f"{user.first_name} {user.last_name}".strip() or user.username
    elements.append(Paragraph(name, title_style))
    elements.append(Paragraph(user.email, normal_style))
    
    if user.bio:
        elements.append(Paragraph(user.bio, normal_style))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # Contact Information
    elements.append(Paragraph("CONTACT INFORMATION", heading_style))
    contact_data = [
        ['Email:', user.email],
        ['Experience Level:', f"{user.experience_years} years"],
    ]
    contact_table = Table(contact_data, colWidths=[1.5*inch, 4*inch])
    contact_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(contact_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # Skills Section
    try:
        skills = json.loads(user.skills) if user.skills else []
    except:
        skills = []
    
    if skills:
        elements.append(Paragraph("TECHNICAL SKILLS", heading_style))
        skills_text = ', '.join(skills[:15])  # Limit to 15 skills for readability
        elements.append(Paragraph(skills_text, normal_style))
        elements.append(Spacer(1, 0.2*inch))
    
    # Interests Section
    try:
        interests = json.loads(user.interests) if user.interests else []
    except:
        interests = []
    
    if interests:
        elements.append(Paragraph("CAREER INTERESTS", heading_style))
        interests_text = ', '.join(interests[:10])  # Limit to 10 interests
        elements.append(Paragraph(interests_text, normal_style))
        elements.append(Spacer(1, 0.2*inch))
    
    # Career Progress Section
    from careers.models import CareerProgress
    career_progresses = CareerProgress.objects.filter(user=user).select_related('career_path')
    
    if career_progresses.exists():
        elements.append(Paragraph("CAREER DEVELOPMENT", heading_style))
        
        career_data = [['Career Path', 'Progress', 'Status']]
        for progress in career_progresses:
            status = '✓ In Progress' if progress.progress_percentage < 100 else '✓ Completed'
            career_data.append([
                progress.career_path.title,
                f"{progress.progress_percentage}%",
                status
            ])
        
        career_table = Table(career_data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
        career_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#FF9500')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#667eea')),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
        ]))
        elements.append(career_table)
        elements.append(Spacer(1, 0.2*inch))
    
    # Learning Achievements Section
    from quizzes.models import QuizAttempt
    from games.models import GameProgress
    
    completed_quizzes = QuizAttempt.objects.filter(user=user).values('quiz').distinct().count()
    completed_games = GameProgress.objects.filter(user=user).values('game').distinct().count()
    
    elements.append(Paragraph("LEARNING ACHIEVEMENTS", heading_style))
    
    achievements_data = [
        ['Quizzes Completed', str(completed_quizzes)],
        ['Games Completed', str(completed_games)],
        ['Career Paths Started', str(career_progresses.count())],
    ]
    
    achievements_table = Table(achievements_data, colWidths=[3.5*inch, 1.5*inch])
    achievements_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#FF9500')),
    ]))
    elements.append(achievements_table)
    
    # Footer
    elements.append(Spacer(1, 0.3*inch))
    footer_text = f"Generated on {datetime.now().strftime('%B %d, %Y')} | Career Path Platform"
    elements.append(Paragraph(footer_text, ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=TA_CENTER
    )))
    
    # Build PDF
    doc.build(elements)
    
    # Return as response
    buffer.seek(0)
    response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Resume_{user.username}_{datetime.now().strftime("%Y%m%d")}.pdf"'
    
    return response
