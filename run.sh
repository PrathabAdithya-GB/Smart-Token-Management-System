#!/bin/bash
# Smart Token System - Setup & Run Script

cd "$(dirname "$0")"

echo "======================================"
echo "  SmartQ - Smart Token System Setup"
echo "======================================"

# Install Django if not present
pip install django --break-system-packages -q 2>/dev/null || pip install django -q

echo "[1/4] Installing dependencies..."
pip install django --break-system-packages -q 2>/dev/null

echo "[2/4] Running database migrations..."
DJANGO_SETTINGS_MODULE=settings python -c "
import django, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath('.')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()
from django.core.management import call_command
call_command('makemigrations', 'token_app', verbosity=0)
call_command('migrate', verbosity=0)
print('  ✓ Database ready')
"

echo "[3/4] Creating demo accounts..."
DJANGO_SETTINGS_MODULE=settings python -c "
import django, os, sys
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
sys.path.insert(0, '.')
django.setup()
from django.contrib.auth.models import User

# Admin account
if not User.objects.filter(username='admin@smartq.com').exists():
    u = User.objects.create_superuser('admin@smartq.com', 'admin@smartq.com', 'admin123')
    u.first_name = 'System'; u.last_name = 'Admin'; u.save()
    print('  ✓ Admin account: admin@smartq.com / admin123')
else:
    print('  ✓ Admin account already exists')

# Demo user
if not User.objects.filter(username='user@smartq.com').exists():
    u = User.objects.create_user('user@smartq.com', 'user@smartq.com', 'user123')
    u.first_name = 'Demo'; u.last_name = 'User'; u.save()
    print('  ✓ Demo user: user@smartq.com / user123')
else:
    print('  ✓ Demo user already exists')
"

echo ""
echo "======================================"
echo "  ✅ Setup complete!"
echo "======================================"
echo ""
echo "  🌐 Access the app at: http://127.0.0.1:8000"
echo ""
echo "  Demo Accounts:"
echo "  👤 User:  user@smartq.com   / user123"
echo "  🔑 Admin: admin@smartq.com  / admin123"
echo ""
echo "  Admin Panel:  http://127.0.0.1:8000/admin-dashboard/"
echo "  Django Admin: http://127.0.0.1:8000/admin/"
echo ""
echo "[4/4] Starting development server..."
echo "======================================"

DJANGO_SETTINGS_MODULE=settings python -m django runserver 0.0.0.0:8000
