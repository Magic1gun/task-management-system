from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from tasks.models import Project, Task
from datetime import datetime, timedelta

User = get_user_model()

class Command(BaseCommand):
    help = 'Initialize demo data (safe for existing users)'

    def handle(self, *args, **options):
        # Create demo users only if they don't exist
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_superuser': True,
                'is_staff': True,
                'role': 'admin'
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('Created admin user'))
        
        manager, created = User.objects.get_or_create(
            username='manager',
            defaults={
                'email': 'manager@example.com',
                'role': 'manager'
            }
        )
        if created:
            manager.set_password('manager123')
            manager.save()
            self.stdout.write(self.style.SUCCESS('Created manager user'))
        
        member, created = User.objects.get_or_create(
            username='member',
            defaults={
                'email': 'member@example.com',
                'role': 'member'
            }
        )
        if created:
            member.set_password('member123')
            member.save()
            self.stdout.write(self.style.SUCCESS('Created member user'))
        
        # Create demo project
        project, created = Project.objects.get_or_create(
            name='Website Redesign',
            defaults={
                'description': 'Complete redesign of company website',
                'owner': admin
            }
        )
        
        if created:
            # Create demo tasks only if project is new
            Task.objects.create(
                title='Design homepage mockup',
                description='Create modern homepage design',
                assignee=manager,
                reporter=admin,
                project=project,
                due_date=datetime.now() + timedelta(days=7),
                priority='high'
            )
            
            Task.objects.create(
                title='Implement responsive layout',
                description='Make website mobile-friendly',
                assignee=member,
                reporter=manager,
                project=project,
                due_date=datetime.now() + timedelta(days=14),
                priority='medium'
            )
        
        self.stdout.write(self.style.SUCCESS('Demo data initialization complete!'))