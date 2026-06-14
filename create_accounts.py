"""
Run this once after migrations to create demo accounts.
Called automatically by setup_and_run.bat
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from django.contrib.auth.models import User

# Admin account
if not User.objects.filter(username='admin@smartq.com').exists():
    u = User.objects.create_superuser(
        username='admin@smartq.com',
        email='admin@smartq.com',
        password='admin123'
    )
    u.first_name = 'System'
    u.last_name  = 'Admin'
    u.save()
    print('  Created admin: admin@smartq.com / admin123')
else:
    print('  Admin account already exists.')

# Demo user
if not User.objects.filter(username='user@smartq.com').exists():
    u = User.objects.create_user(
        username='user@smartq.com',
        email='user@smartq.com',
        password='user123'
    )
    u.first_name = 'Demo'
    u.last_name  = 'User'
    u.save()
    print('  Created user: user@smartq.com / user123')
else:
    print('  Demo user already exists.')

print('  Done.')
