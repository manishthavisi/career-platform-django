from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from quizzes.models import Quiz, Question, QuizAttempt, QuestionAnswer
import json

@login_required(login_url='login')
def quiz_center(request):
    quizzes = Quiz.objects.all()
    user_attempts = QuizAttempt.objects.filter(user=request.user, is_completed=True)
    attempts_by_quiz = {attempt.quiz_id: attempt for attempt in user_attempts}
    quiz_data = [(quiz, attempts_by_quiz.get(quiz.id)) for quiz in quizzes]
    total_quizzes = quizzes.count()
    completed_quizzes = user_attempts.count()
    progress_percent = round((completed_quizzes / total_quizzes) * 100, 1) if total_quizzes else 0
    
    context = {
        'quiz_data': quiz_data,
        'total_quizzes': total_quizzes,
        'completed_quizzes': completed_quizzes,
        'progress_percent': progress_percent,
    }
    return render(request, 'quizzes/quiz_center.html', context)


@login_required(login_url='login')
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.get_questions()
    
    # Get or create quiz attempt
    attempt, created = QuizAttempt.objects.get_or_create(
        user=request.user,
        quiz=quiz,
        defaults={'total_questions': questions.count()}
    )
    
    # Get already answered questions
    answered_questions = QuestionAnswer.objects.filter(attempt=attempt).values_list('question_id', flat=True)
    
    if request.method == 'POST':
        # Process all answers
        correct_count = 0
        total_weight = 0
        
        for question in questions:
            answer_key = f'answer_{question.id}'
            user_answer = request.POST.get(answer_key, '').strip()
            
            if user_answer:
                correct_answer = (question.correct_answer or '').strip()
                is_correct = user_answer.casefold() == correct_answer.casefold()
                
                if is_correct:
                    correct_count += 1
                    total_weight += question.weight
                
                # Save or update question answer
                QuestionAnswer.objects.update_or_create(
                    attempt=attempt,
                    question=question,
                    defaults={
                        'user_answer': user_answer,
                        'is_correct': is_correct,
                    }
                )
        
        # Calculate score
        total_possible_weight = sum(q.weight for q in questions)
        score = round((total_weight / total_possible_weight) * 100, 1) if total_possible_weight else 0
        
        # Update attempt
        attempt.score = score
        attempt.correct_answers = correct_count
        attempt.is_completed = True
        attempt.completed_at = timezone.now()
        attempt.save()
        
        return redirect('quiz_center')
    
    context = {
        'quiz': quiz,
        'questions': questions,
        'attempt': attempt,
        'answered_questions': answered_questions,
    }
    return render(request, 'quizzes/quiz_detail.html', context)
