from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from tasks.models import Task, Project
from datetime import datetime, timedelta
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Initialize demo data for Python 3.13'

    def handle(self, *args, **options):
        # Python 3.13优化：使用get_or_create
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@taskmanager.com'}
        )
        if created:
            admin.set_password('Admin@123')
            admin.save()
        
        # Python 3.13优化：批量创建
        projects = ["Website Redesign", "Mobile App", "API Development"]
        for name in projects:
            project, _ = Project.objects.get_or_create(
                name=name,
                defaults={'description': f'{name} implementation', 'owner': admin}
            )
            
            # Python 3.13 f-string优化
            for i in range(3):
                Task.objects.create(
                    title=f"{name} Task {i+1}",
                    description=f"Python 3.13 optimized task for {name}",
                    assignee=admin,
                    reporter=admin,
                    project=project,
                    status=random.choice(['todo', 'in_progress', 'done']),
                    priority=random.choice(['low', 'medium', 'high']),
                    due_date=datetime.now() + timedelta(days=random.randint(1, 30))
                )
        
        self.stdout.write(self.style.SUCCESS('✅ Python 3.13 demo data created!'))