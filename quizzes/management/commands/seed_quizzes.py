from django.core.management.base import BaseCommand
from quizzes.models import Quiz, Question
import json

class Command(BaseCommand):
    help = 'Seed quizzes with 15 questions each'

    def handle(self, *args, **kwargs):
        # Clear existing data
        Quiz.objects.all().delete()
        
        # Skills Assessment Quiz with 15 questions
        skills_quiz = Quiz.objects.create(
            title='Skills Assessment Quiz',
            description='Evaluate your technical and professional skills across various domains',
            detailed_information='This comprehensive skills assessment evaluates your proficiency in programming fundamentals, data structures, debugging, web technologies, and professional competencies. It provides insights into your technical depth and readiness for various career paths in tech. The assessment covers core concepts that are essential for software development roles.',
            category='skills',
            reference_links=json.dumps([
                {
                    'title': 'Data Structures & Algorithms Guide',
                    'url': 'https://www.youtube.com/playlist?list=PLDzeHZWIZsTqO3iV4Z1BjjZbcsO9qfUnS',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Python Tutorial for Beginners',
                    'url': 'https://www.youtube.com/watch?v=kqtjlqSXKN8',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Web Development Fundamentals',
                    'url': 'https://developer.mozilla.org/en-US/docs/Web',
                    'platform': 'MDN Documentation'
                },
                {
                    'title': 'Git & Version Control',
                    'url': 'https://www.youtube.com/watch?v=RGOj5yH7evk',
                    'platform': 'YouTube'
                },
                {
                    'title': 'RESTful API Design Course',
                    'url': 'https://www.youtube.com/watch?v=SLwpqD8n3d0',
                    'platform': 'YouTube'
                }
            ])
        )
        
        skills_questions = [
            {
                'question_text': 'What is the primary purpose of a loop in programming?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'To repeat code blocks multiple times',
                    'To define functions',
                    'To create variables',
                    'To import libraries'
                ]),
                'correct_answer': 'To repeat code blocks multiple times',
                'order': 1
            },
            {
                'question_text': 'Which data structure is best for fast lookups by key?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'List',
                    'Dictionary (Hash Map)',
                    'Queue',
                    'Stack'
                ]),
                'correct_answer': 'Dictionary (Hash Map)',
                'order': 2
            },
            {
                'question_text': 'What is the first step when debugging a problem?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Reproduce the issue reliably',
                    'Rewrite the code from scratch',
                    'Ignore warnings and errors',
                    'Change multiple parts at once'
                ]),
                'correct_answer': 'Reproduce the issue reliably',
                'order': 3
            },
            {
                'question_text': 'Which of these is NOT a CSS property?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'margin',
                    'padding',
                    'alignment',
                    'color'
                ]),
                'correct_answer': 'alignment',
                'order': 4
            },
            {
                'question_text': 'What does API stand for?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Application Programming Interface',
                    'Advanced Programming Integration',
                    'Automatic Process Implementation',
                    'Applied Program Instruction'
                ]),
                'correct_answer': 'Application Programming Interface',
                'order': 5
            },
            {
                'question_text': 'What is the purpose of version control systems like Git?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Track changes and collaborate on code',
                    'Compile programs faster',
                    'Design user interfaces',
                    'Encrypt data'
                ]),
                'correct_answer': 'Track changes and collaborate on code',
                'order': 6
            },
            {
                'question_text': 'What is a database index used for?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Speed up data retrieval',
                    'Store backup data',
                    'Encrypt database entries',
                    'Delete old records'
                ]),
                'correct_answer': 'Speed up data retrieval',
                'order': 7
            },
            {
                'question_text': 'What does OOP stand for in programming?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Object-Oriented Programming',
                    'Organized Output Processing',
                    'Optimized Operation Procedure',
                    'Open Operating Protocol'
                ]),
                'correct_answer': 'Object-Oriented Programming',
                'order': 8
            },
            {
                'question_text': 'Which HTTP method is used to retrieve data?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'GET',
                    'POST',
                    'DELETE',
                    'PUT'
                ]),
                'correct_answer': 'GET',
                'order': 9
            },
            {
                'question_text': 'What is the purpose of a constructor in OOP?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Initialize object properties when created',
                    'Destroy objects',
                    'Compile the class',
                    'Create static methods'
                ]),
                'correct_answer': 'Initialize object properties when created',
                'order': 10
            },
            {
                'question_text': 'Rate your proficiency in problem-solving',
                'question_type': 'rating',
                'options': json.dumps(['Beginner', 'Basic', 'Intermediate', 'Advanced', 'Expert']),
                'correct_answer': '5',
                'order': 11
            },
            {
                'question_text': 'Rate your communication skills',
                'question_type': 'rating',
                'options': json.dumps(['Poor', 'Fair', 'Good', 'Very Good', 'Excellent']),
                'correct_answer': '5',
                'order': 12
            },
            {
                'question_text': 'Rate your teamwork abilities',
                'question_type': 'rating',
                'options': json.dumps(['Poor', 'Fair', 'Good', 'Very Good', 'Excellent']),
                'correct_answer': '5',
                'order': 13
            },
            {
                'question_text': 'What is your current professional experience level?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Student - No professional experience',
                    'Fresher - Less than 1 year',
                    'Junior - 1-3 years',
                    'Mid-level - 3-7 years',
                    'Senior - 7+ years'
                ]),
                'correct_answer': 'Student - No professional experience',
                'order': 14
            },
            {
                'question_text': 'Rate your adaptability to new technologies',
                'question_type': 'rating',
                'options': json.dumps(['Low', 'Below Average', 'Average', 'Above Average', 'Very High']),
                'correct_answer': '5',
                'order': 15
            }
        ]
        
        for q_data in skills_questions:
            Question.objects.create(quiz=skills_quiz, **q_data)
        
        self.stdout.write(self.style.SUCCESS(f'Created Skills Assessment Quiz with 15 questions'))
        
        # Interest Assessment Quiz with 15 questions
        interest_quiz = Quiz.objects.create(
            title='Career Interest Assessment',
            description='Discover your career interests and what motivates you professionally',
            detailed_information='This interest assessment helps you discover your professional preferences and career motivations. It identifies which technology domains excite you, your preferred work environments, and the types of challenges that motivate you. Understanding your interests is crucial for choosing a fulfilling career path. The assessment analyzes your preferences across multiple technology domains and work styles to recommend the most suitable career paths.',
            category='interests',
            reference_links=json.dumps([
                {
                    'title': 'Career Path Exploration Guide',
                    'url': 'https://www.youtube.com/watch?v=8Ug6jF6OjJ4',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Tech Careers Overview',
                    'url': 'https://www.youtube.com/playlist?list=PLrAXtmErZgOeiKm4sgNOknGvNjby9efdf',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Personality Types in Tech',
                    'url': 'https://www.youtube.com/watch?v=qhVYM8PJdUc',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Startup vs Corporate Environment',
                    'url': 'https://www.youtube.com/watch?v=v8C7D0-QH7Q',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Technology Specializations Guide',
                    'url': 'https://www.edx.org/professional-certificate',
                    'platform': 'EdX'
                }
            ])
        )
        
        interest_questions = [
            {
                'question_text': 'Which career area interests you the most?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Technology & Engineering',
                    'Design & Creative',
                    'Business & Finance',
                    'People & Communication'
                ]),
                'correct_answer': 'Technology & Engineering',
                'order': 1
            },
            {
                'question_text': 'How do you prefer to solve problems?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Through analytical thinking and data',
                    'Using creativity and innovation',
                    'By understanding people and collaboration',
                    'With systematic processes and optimization'
                ]),
                'correct_answer': 'Through analytical thinking and data',
                'order': 2
            },
            {
                'question_text': 'What type of work environment do you prefer?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Fast-paced and dynamic startups',
                    'Structured corporate environments',
                    'Creative and collaborative spaces',
                    'Flexible remote work options'
                ]),
                'correct_answer': 'Fast-paced and dynamic startups',
                'order': 3
            },
            {
                'question_text': 'What motivates you most in your career?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Solving challenging problems',
                    'Helping and working with people',
                    'Building creative solutions',
                    'Achieving leadership and growth'
                ]),
                'correct_answer': 'Solving challenging problems',
                'order': 4
            },
            {
                'question_text': 'Which aspect of tech interests you most?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Building user-facing products',
                    'Infrastructure and systems',
                    'Data analysis and insights',
                    'User experience and design'
                ]),
                'correct_answer': 'Building user-facing products',
                'order': 5
            },
            {
                'question_text': 'What excites you about technology?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Creating innovative solutions',
                    'Automating processes',
                    'Connecting people',
                    'Analyzing patterns and trends'
                ]),
                'correct_answer': 'Creating innovative solutions',
                'order': 6
            },
            {
                'question_text': 'Rate your interest in learning technical skills like programming',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 7
            },
            {
                'question_text': 'Rate your interest in artificial intelligence and machine learning',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 8
            },
            {
                'question_text': 'Rate your interest in web development',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 9
            },
            {
                'question_text': 'Rate your interest in mobile app development',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 10
            },
            {
                'question_text': 'Which work style appeals to you?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Independent deep work',
                    'Collaborative team projects',
                    'Mix of both',
                    'Leading and mentoring others'
                ]),
                'correct_answer': 'Mix of both',
                'order': 11
            },
            {
                'question_text': 'What role do you see yourself in?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Technical specialist',
                    'Project manager',
                    'Creative designer',
                    'Business analyst'
                ]),
                'correct_answer': 'Technical specialist',
                'order': 12
            },
            {
                'question_text': 'Rate your interest in cybersecurity',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 13
            },
            {
                'question_text': 'Rate your interest in cloud computing',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 14
            },
            {
                'question_text': 'Rate your interest in data science and analytics',
                'question_type': 'rating',
                'options': json.dumps(['Not interested', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 15
            }
        ]
        
        for q_data in interest_questions:
            Question.objects.create(quiz=interest_quiz, **q_data)
        
        self.stdout.write(self.style.SUCCESS(f'Created Career Interest Assessment with 15 questions'))
        
        # Learning Style Quiz with 15 questions
        learning_quiz = Quiz.objects.create(
            title='Learning Style Assessment',
            description='Identify how you learn best and your preferred learning methods',
            detailed_information='This assessment identifies your unique learning style and preferences. Everyone learns differently - some prefer visual learning through videos and diagrams, others through reading and documentation, while many learn best through hands-on practice. Understanding your learning style helps you choose the most effective resources and study methods. This assessment analyzes your preferences for visual, reading-based, and kinesthetic (hands-on) learning to optimize your educational journey.',
            category='learning_style',
            reference_links=json.dumps([
                {
                    'title': 'Learning Styles & Methods',
                    'url': 'https://www.youtube.com/watch?v=H7kHQ4XUKtk',
                    'platform': 'YouTube'
                },
                {
                    'title': 'How to Learn Effectively',
                    'url': 'https://www.coursera.org/learn/learning-how-to-learn',
                    'platform': 'Coursera'
                },
                {
                    'title': 'Visual Learning Techniques',
                    'url': 'https://www.youtube.com/watch?v=C5PQOQX0u0c',
                    'platform': 'YouTube'
                },
                {
                    'title': 'Programming Learning Resources',
                    'url': 'https://www.codecademy.com/',
                    'platform': 'Codecademy'
                },
                {
                    'title': 'Cognitive Learning Theory',
                    'url': 'https://www.youtube.com/watch?v=L4bNDlVfELo',
                    'platform': 'YouTube'
                }
            ])
        )
        
        learning_questions = [
            {
                'question_text': 'How do you learn best?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Through hands-on coding projects',
                    'By reading documentation and tutorials',
                    'Through structured courses',
                    'By learning from others and mentoring'
                ]),
                'correct_answer': 'Through hands-on coding projects',
                'order': 1
            },
            {
                'question_text': 'When working in a team, you prefer to:',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Take the lead and coordinate tasks',
                    'Contribute ideas and support others',
                    'Focus on your assigned tasks independently',
                    'Facilitate discussions and resolve conflicts'
                ]),
                'correct_answer': 'Contribute ideas and support others',
                'order': 2
            },
            {
                'question_text': 'How comfortable are you with self-learning new topics?',
                'question_type': 'rating',
                'options': json.dumps(['Not comfortable', 'Slightly', 'Moderately', 'Very', 'Extremely']),
                'correct_answer': '5',
                'order': 3
            },
            {
                'question_text': 'What is your preferred learning pace?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Fast-paced with quick iterations',
                    'Moderate pace with practice time',
                    'Slow and steady with deep understanding',
                    'Variable depending on the topic'
                ]),
                'correct_answer': 'Moderate pace with practice time',
                'order': 4
            },
            {
                'question_text': 'How do you prefer to receive feedback?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Immediate and frequent',
                    'Periodic with detailed explanations',
                    'After completing milestones',
                    'Through peer reviews'
                ]),
                'correct_answer': 'Periodic with detailed explanations',
                'order': 5
            },
            {
                'question_text': 'Which learning resource do you prefer?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Video tutorials',
                    'Written documentation',
                    'Interactive coding exercises',
                    'Live instructor-led sessions'
                ]),
                'correct_answer': 'Interactive coding exercises',
                'order': 6
            },
            {
                'question_text': 'How do you approach a new programming language?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Start building projects immediately',
                    'Read through documentation first',
                    'Take a structured course',
                    'Learn from code examples'
                ]),
                'correct_answer': 'Start building projects immediately',
                'order': 7
            },
            {
                'question_text': 'Rate your preference for visual learning (diagrams, videos)',
                'question_type': 'rating',
                'options': json.dumps(['Low', 'Below Average', 'Average', 'High', 'Very High']),
                'correct_answer': '5',
                'order': 8
            },
            {
                'question_text': 'Rate your preference for reading-based learning',
                'question_type': 'rating',
                'options': json.dumps(['Low', 'Below Average', 'Average', 'High', 'Very High']),
                'correct_answer': '5',
                'order': 9
            },
            {
                'question_text': 'Rate your preference for hands-on practice',
                'question_type': 'rating',
                'options': json.dumps(['Low', 'Below Average', 'Average', 'High', 'Very High']),
                'correct_answer': '5',
                'order': 10
            },
            {
                'question_text': 'How do you handle challenging concepts?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Break them down into smaller parts',
                    'Ask for help immediately',
                    'Research multiple resources',
                    'Practice until mastered'
                ]),
                'correct_answer': 'Break them down into smaller parts',
                'order': 11
            },
            {
                'question_text': 'What time of day do you learn best?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Early morning',
                    'Afternoon',
                    'Evening',
                    'Late night'
                ]),
                'correct_answer': 'Early morning',
                'order': 12
            },
            {
                'question_text': 'Rate your ability to stay focused for extended periods',
                'question_type': 'rating',
                'options': json.dumps(['Poor', 'Fair', 'Good', 'Very Good', 'Excellent']),
                'correct_answer': '5',
                'order': 13
            },
            {
                'question_text': 'How do you prefer to organize your learning?',
                'question_type': 'multiple_choice',
                'options': json.dumps([
                    'Structured schedule with specific topics',
                    'Flexible based on interest',
                    'Project-based learning',
                    'Following a curriculum'
                ]),
                'correct_answer': 'Project-based learning',
                'order': 14
            },
            {
                'question_text': 'Rate your motivation for continuous learning',
                'question_type': 'rating',
                'options': json.dumps(['Low', 'Below Average', 'Average', 'High', 'Very High']),
                'correct_answer': '5',
                'order': 15
            }
        ]
        
        for q_data in learning_questions:
            Question.objects.create(quiz=learning_quiz, **q_data)
        
        self.stdout.write(self.style.SUCCESS(f'Created Learning Style Assessment with 15 questions'))
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded 3 quizzes with 15 questions each!'))