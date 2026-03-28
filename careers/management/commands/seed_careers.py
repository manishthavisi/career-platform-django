from django.core.management.base import BaseCommand
from careers.models import CareerPath
import json

class Command(BaseCommand):
    help = 'Seed sample career paths'

    def handle(self, *args, **kwargs):
        careers_data = [
            {
                'title': 'Full Stack Developer',
                'description': 'Develop and maintain web applications using modern technologies',
                'salary_range': '₹66,40,000 - ₹1,24,50,000',
                'job_outlook': 'Growing',
                'required_skills': json.dumps(['JavaScript', 'Python', 'React', 'Django', 'SQL']),
                'suggested_interests': json.dumps(['Web Development', 'Problem Solving', 'Technology']),
                'education_required': "Bachelor's in Computer Science",
                'experience_required': 2,
                'phase_one_title': 'Basic',
                'phase_one_duration': '0-6 months',
                'phase_one_description': 'Learn HTML, CSS, JavaScript fundamentals, Git basics, and build 2–3 static web pages with responsive layouts.',
                'phase_two_title': 'Intermediate',
                'phase_two_duration': '6-12 months',
                'phase_two_description': 'Build dynamic UIs with React, connect APIs, learn Django/Node.js basics, and create one full CRUD web app.',
                'phase_three_title': 'Advanced',
                'phase_three_duration': '12-24 months',
                'phase_three_description': 'Design scalable architecture, optimize performance, secure applications, write tests, and deploy production apps.',
                'company_examples': json.dumps(['Google', 'Facebook', 'Amazon', 'Netflix', 'Uber']),
                'learning_resources': json.dumps([
                    'freeCodeCamp Full Stack (YouTube): https://www.youtube.com/@freecodecamp',
                    'Traversy Media (YouTube): https://www.youtube.com/@TraversyMedia',
                    'Django for Beginners (YouTube): https://www.youtube.com/@DennisIvy',
                    'React Crash Course (YouTube): https://www.youtube.com/@academind',
                    'CS50 Web Programming (YouTube): https://www.youtube.com/@cs50'
                ]),
            },
            {
                'title': 'Data Scientist',
                'description': 'Analyze complex datasets and build predictive models for business insights',
                'salary_range': '₹74,70,000 - ₹1,49,40,000',
                'job_outlook': 'Rapidly Growing',
                'required_skills': json.dumps(['Python', 'R', 'Machine Learning', 'SQL', 'Statistics']),
                'suggested_interests': json.dumps(['Data Analysis', 'Machine Learning', 'Statistics', 'Problem Solving']),
                'education_required': "Master's in Data Science or related field",
                'experience_required': 3,
                'phase_one_title': 'Basic',
                'phase_one_duration': '0-6 months',
                'phase_one_description': 'Learn Python basics, statistics, probability, and practice data cleaning using pandas and NumPy.',
                'phase_two_title': 'Intermediate',
                'phase_two_duration': '6-12 months',
                'phase_two_description': 'Build ML models (regression/classification), create visualizations, and complete 2–3 Kaggle projects.',
                'phase_three_title': 'Advanced',
                'phase_three_duration': '12-36 months',
                'phase_three_description': 'Deploy models, work with big data tools, MLOps pipelines, and drive business impact with analytics.',
                'company_examples': json.dumps(['Google', 'Microsoft', 'Amazon', 'IBM', 'Tesla']),
                'learning_resources': json.dumps([
                    'Data Science Full Course (YouTube): https://www.youtube.com/live/xPh5ihBWang?si=nOcC_7jPTPvn-rQr',
                    'Kaggle Learn (YouTube): https://www.youtube.com/@kaggle',
                    'Andrew Ng ML Course (YouTube): https://www.youtube.com/@AndrewNg',
                    'StatQuest (YouTube): https://www.youtube.com/@statquest',
                    'Data School (YouTube): https://www.youtube.com/@DataSchool',
                    'fast.ai (YouTube): https://www.youtube.com/@fastdotai'
                ]),
            },
            {
                'title': 'Product Manager',
                'description': 'Lead product strategy, vision, and roadmap for digital products',
                'salary_range': '₹83,00,000 - ₹1,66,00,000',
                'job_outlook': 'Growing',
                'required_skills': json.dumps(['Leadership', 'Analytics', 'Communication', 'Strategic Thinking', 'User Research']),
                'suggested_interests': json.dumps(['Business Strategy', 'User Experience', 'Leadership', 'Innovation']),
                'education_required': "Bachelor's in any field (MBA preferred)",
                'experience_required': 5,
                'phase_one_title': 'Basic',
                'phase_one_duration': '0-6 months',
                'phase_one_description': 'Learn PM fundamentals, problem discovery, user interviews, and create simple PRDs and user stories.',
                'phase_two_title': 'Intermediate',
                'phase_two_duration': '6-18 months',
                'phase_two_description': 'Build product roadmaps, prioritize with frameworks, run experiments, and collaborate with engineering/design.',
                'phase_three_title': 'Advanced',
                'phase_three_duration': '18-60 months',
                'phase_three_description': 'Lead portfolios, align strategy with business goals, and mentor teams while scaling product growth.',
                'company_examples': json.dumps(['Apple', 'Meta', 'Google', 'Slack', 'Notion']),
                'learning_resources': json.dumps([
                    'Product School (YouTube): https://www.youtube.com/@ProductSchool',
                    'Mind the Product (YouTube): https://www.youtube.com/@MindTheProduct',
                    'Lenny’s Podcast (YouTube): https://www.youtube.com/@LennysPodcast',
                    'Strategyzer (YouTube): https://www.youtube.com/@strategyzer',
                    'Google PM Talks (YouTube): https://www.youtube.com/@GoogleDevelopers'
                ]),
            },
            {
                'title': 'UI/UX Designer',
                'description': 'Design intuitive and beautiful user interfaces and experiences',
                'salary_range': '₹58,10,000 - ₹1,07,90,000',
                'job_outlook': 'Growing',
                'required_skills': json.dumps(['Figma', 'Adobe XD', 'Prototyping', 'User Research', 'Interaction Design']),
                'suggested_interests': json.dumps(['Design', 'User Experience', 'Creativity', 'Problem Solving']),
                'education_required': "Bachelor's in Design or related field",
                'experience_required': 1,
                'phase_one_title': 'Basic',
                'phase_one_duration': '0-6 months',
                'phase_one_description': 'Learn design principles, typography, color, and basic Figma; build 2–3 UI mockups.',
                'phase_two_title': 'Intermediate',
                'phase_two_duration': '6-12 months',
                'phase_two_description': 'Conduct UX research, create wireframes/prototypes, and complete a full case study portfolio.',
                'phase_three_title': 'Advanced',
                'phase_three_duration': '12-36 months',
                'phase_three_description': 'Lead design systems, run usability testing, and collaborate on product strategy decisions.',
                'company_examples': json.dumps(['Apple', 'Google', 'Airbnb', 'Figma', 'Stripe']),
                'learning_resources': json.dumps([
                    'Flux Academy (YouTube): https://www.youtube.com/@FluxAcademy',
                    'DesignCourse (YouTube): https://www.youtube.com/@DesignCourse',
                    'Figma (YouTube): https://www.youtube.com/@Figma',
                    'NNgroup (YouTube): https://www.youtube.com/@NNgroup',
                    'Jesse Showalter (YouTube): https://www.youtube.com/@JesseShowalter'
                ]),
            },
            {
                'title': 'DevOps Engineer',
                'description': 'Manage infrastructure, deployment pipelines, and system reliability',
                'salary_range': '₹83,00,000 - ₹1,49,40,000',
                'job_outlook': 'Rapidly Growing',
                'required_skills': json.dumps(['Docker', 'Kubernetes', 'CI/CD', 'AWS', 'Linux']),
                'suggested_interests': json.dumps(['System Administration', 'Cloud Computing', 'Automation', 'Problem Solving']),
                'education_required': "Bachelor's in Computer Science or related field",
                'experience_required': 3,
                'phase_one_title': 'Basic',
                'phase_one_duration': '0-6 months',
                'phase_one_description': 'Learn Linux commands, networking basics, Git, and fundamentals of cloud services (AWS/GCP/Azure).',
                'phase_two_title': 'Intermediate',
                'phase_two_duration': '6-12 months',
                'phase_two_description': 'Build CI/CD pipelines, use Docker, manage containers, and deploy apps using Kubernetes basics.',
                'phase_three_title': 'Advanced',
                'phase_three_duration': '12-36 months',
                'phase_three_description': 'Design scalable infrastructure, implement monitoring/alerting, optimize costs, and improve reliability.',
                'company_examples': json.dumps(['Netflix', 'Uber', 'Amazon', 'Shopify', 'GitHub']),
                'learning_resources': json.dumps([
                    'TechWorld with Nana (YouTube): https://www.youtube.com/@TechWorldwithNana',
                    'KodeKloud (YouTube): https://www.youtube.com/@kodekloud',
                    'AWS (YouTube): https://www.youtube.com/@AmazonWebServices',
                    'Google Cloud Tech (YouTube): https://www.youtube.com/@googlecloudtech',
                    'The DevOps Toolkit (YouTube): https://www.youtube.com/@TheDevOpsToolkit'
                ]),
            },
        ]

        for career_data in careers_data:
            career, created = CareerPath.objects.get_or_create(
                title=career_data['title'],
                defaults=career_data
            )
            if not created:
                # Update existing record with new data
                for field, value in career_data.items():
                    setattr(career, field, value)
                career.save()
                self.stdout.write(self.style.SUCCESS(f"Updated career: {career_data['title']}"))
            else:
                self.stdout.write(self.style.SUCCESS(f"Created career: {career_data['title']}"))
