from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from recommendations.models import Recommendation
from careers.models import CareerPath
import json

User = get_user_model()

class Command(BaseCommand):
    help = 'Create sample recommendations for users with detailed insights and resources'

    def handle(self, *args, **kwargs):
        try:
            # Get first user or create one for testing
            user = User.objects.first()
            if not user:
                self.stdout.write(self.style.WARNING('No users found. Create a user first.'))
                return
            
            # Get all career paths
            careers = CareerPath.objects.all()
            if not careers.exists():
                self.stdout.write(self.style.WARNING('No careers found. Seed careers first.'))
                return
            
            # Create recommendations with detailed insights
            recommendations_data = [
                {
                    'career': CareerPath.objects.filter(title__icontains='Full Stack').first(),
                    'match_score': 92.5,
                    'skills_match': 95.0,
                    'interests_match': 90.0,
                    'experience_match': 85.0,
                    'reason': 'Your strong programming skills and interest in building complete applications make this an excellent fit.',
                    'detailed_insights': '''You demonstrate exceptional aptitude for Full Stack Development. Your proficiency in both frontend and backend technologies aligns perfectly with industry demands. Your problem-solving skills and collaborative mindset make you well-suited for this role. Consider deepening your knowledge in modern frameworks and DevOps practices to advance in this career.''',
                    'resources': [
                        {'title': 'Full Stack Web Development', 'url': 'https://www.youtube.com/watch?v=gXrqeZ6Jqpk', 'type': 'Video Course'},
                        {'title': 'MERN Stack Tutorial', 'url': 'https://www.youtube.com/watch?v=aiBoVn9Yq60', 'type': 'Video Course'},
                        {'title': 'Node.js & Express', 'url': 'https://nodejs.org/en/docs/', 'type': 'Documentation'},
                        {'title': 'React Official Guide', 'url': 'https://react.dev', 'type': 'Documentation'},
                        {'title': 'Full Stack Roadmap', 'url': 'https://roadmap.sh/full-stack', 'type': 'Learning Path'}
                    ]
                },
                {
                    'career': CareerPath.objects.filter(title__icontains='Data Scientist').first(),
                    'match_score': 87.0,
                    'skills_match': 88.0,
                    'interests_match': 87.0,
                    'experience_match': 85.0,
                    'reason': 'Your analytical thinking and interest in data-driven solutions position you well for a Data Science career.',
                    'detailed_insights': '''Data Science combines your analytical strengths with creative problem-solving. You have the foundation to excel in this field. Your interest in patterns and trends, combined with programming skills, provides a strong base. Focus on mastering machine learning algorithms and statistical analysis to accelerate your career growth.''',
                    'resources': [
                        {'title': 'Python for Data Science', 'url': 'https://www.youtube.com/watch?v=LHBE6Q9XlzI', 'type': 'Video Course'},
                        {'title': 'Machine Learning A-Z', 'url': 'https://www.youtube.com/watch?v=_qnCsKtFP_w', 'type': 'Video Course'},
                        {'title': 'Pandas Documentation', 'url': 'https://pandas.pydata.org/docs/', 'type': 'Documentation'},
                        {'title': 'Scikit-learn Guide', 'url': 'https://scikit-learn.org/stable/', 'type': 'Documentation'},
                        {'title': 'Data Science Roadmap', 'url': 'https://roadmap.sh/data-science', 'type': 'Learning Path'}
                    ]
                },
                {
                    'career': CareerPath.objects.filter(title__icontains='DevOps').first(),
                    'match_score': 84.5,
                    'skills_match': 82.0,
                    'interests_match': 85.0,
                    'experience_match': 86.0,
                    'reason': 'Your interest in infrastructure and system optimization makes DevOps a promising career path.',
                    'detailed_insights': '''DevOps combines your technical skills with a passion for automation and efficiency. Your experience with deployment and infrastructure management provides a solid foundation. To excel, deepen your expertise in containerization, orchestration, and CI/CD pipelines. Your problem-solving approach aligns perfectly with DevOps principles.''',
                    'resources': [
                        {'title': 'Docker Complete Course', 'url': 'https://www.youtube.com/watch?v=fqMOX6JJhGo', 'type': 'Video Course'},
                        {'title': 'Kubernetes Tutorial', 'url': 'https://www.youtube.com/watch?v=X48VuDVv0do', 'type': 'Video Course'},
                        {'title': 'Docker Documentation', 'url': 'https://docs.docker.com/', 'type': 'Documentation'},
                        {'title': 'Kubernetes Docs', 'url': 'https://kubernetes.io/docs/', 'type': 'Documentation'},
                        {'title': 'DevOps Roadmap', 'url': 'https://roadmap.sh/devops', 'type': 'Learning Path'}
                    ]
                }
            ]
            
            # Create recommendations
            for rec_data in recommendations_data:
                if rec_data['career']:
                    career = rec_data['career']
                    Recommendation.objects.update_or_create(
                        user=user,
                        career_path=career,
                        defaults={
                            'match_score': rec_data['match_score'],
                            'skills_match': rec_data['skills_match'],
                            'interests_match': rec_data['interests_match'],
                            'experience_match': rec_data['experience_match'],
                            'recommendation_reason': rec_data['reason'],
                            'detailed_insights': rec_data['detailed_insights'],
                            'reference_resources': json.dumps(rec_data['resources'])
                        }
                    )
                    self.stdout.write(self.style.SUCCESS(f'Created/Updated recommendation for {career.title}'))
            
            self.stdout.write(self.style.SUCCESS('Successfully seeded recommendations with detailed insights and resources!'))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error seeding recommendations: {str(e)}'))
