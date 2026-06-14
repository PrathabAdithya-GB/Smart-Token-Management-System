from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
import json
from .models import Token, QueueSettings, Notification, ServiceCounter


def is_admin(user):
    return user.is_staff or user.is_superuser


def get_or_create_queue_settings():
    today = timezone.now().date()
    settings, _ = QueueSettings.objects.get_or_create(date=today)
    return settings


# ── AUTH ──────────────────────────────────────────────────────────────────────

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        email      = request.POST.get('email', '').strip()
        password   = request.POST.get('password', '')
        confirm    = request.POST.get('confirm_password', '')

        if password != confirm:
            return JsonResponse({'success': False, 'error': 'Passwords do not match'})
        if User.objects.filter(username=email).exists():
            return JsonResponse({'success': False, 'error': 'Email already registered'})

        user = User.objects.create_user(
            username=email, email=email, password=password,
            first_name=first_name, last_name=last_name
        )
        login(request, user)
        return JsonResponse({'success': True, 'redirect': '/dashboard/'})
    return render(request, 'auth.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard' if request.user.is_staff else 'dashboard')
    if request.method == 'POST':
        email    = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            dest = '/admin-dashboard/' if user.is_staff else '/dashboard/'
            return JsonResponse({'success': True, 'redirect': dest})
        return JsonResponse({'success': False, 'error': 'Invalid email or password'})
    return render(request, 'auth.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ── USER ──────────────────────────────────────────────────────────────────────

@login_required
def dashboard_view(request):
    today = timezone.now().date()
    qs    = get_or_create_queue_settings()

    active_token   = Token.objects.filter(user=request.user, date=today, status__in=['waiting','called']).first()
    notifications  = Notification.objects.filter(user=request.user, is_read=False)[:5]
    token_history  = Token.objects.filter(user=request.user).order_by('-booked_at')[:10]
    waiting_count  = Token.objects.filter(date=today, status='waiting').count()

    context = {
        'queue_settings': qs,
        'active_token':   active_token,
        'notifications':  notifications,
        'token_history':  token_history,
        'waiting_count':  waiting_count,
        'unread_count':   notifications.count(),
    }
    return render(request, 'dashboard.html', context)


@login_required
@require_POST
def book_token(request):
    today = timezone.now().date()
    qs    = get_or_create_queue_settings()

    if not qs.is_open:
        return JsonResponse({'success': False, 'error': 'Queue is currently closed'})

    existing = Token.objects.filter(user=request.user, date=today, status__in=['waiting','called']).first()
    if existing:
        return JsonResponse({'success': False, 'error': f'You already have active token #{existing.token_number}'})

    try:
        data = json.loads(request.body) if request.body else {}
    except Exception:
        data = {}
    service_type = data.get('service_type', 'General Service')

    qs.daily_token_counter += 1
    qs.save()

    token_number = qs.daily_token_counter
    token_code   = f"TKN{today.strftime('%Y%m%d')}{token_number:04d}"

    token = Token.objects.create(
        user=request.user,
        token_number=token_number,
        token_code=token_code,
        service_type=service_type,
        date=today,
    )

    waiting_ahead = Token.objects.filter(date=today, status='waiting', token_number__lt=token_number).count()

    Notification.objects.create(
        user=request.user,
        message=f'Your token #{token_number} has been booked! Service: {service_type}',
        token=token
    )

    return JsonResponse({
        'success': True,
        'token': {
            'id':           token.id,
            'number':       token.token_number,
            'code':         token.token_code,
            'service_type': token.service_type,
            'status':       token.status,
            'booked_at':    token.booked_at.strftime('%I:%M %p'),
            'waiting_ahead': waiting_ahead,
        }
    })


@login_required
@require_POST
def cancel_token(request, token_id):
    token = get_object_or_404(Token, id=token_id, user=request.user)
    if token.status == 'waiting':
        token.status = 'cancelled'
        token.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Cannot cancel this token'})


@login_required
def queue_status_api(request):
    today = timezone.now().date()
    qs    = get_or_create_queue_settings()

    waiting_count   = Token.objects.filter(date=today, status='waiting').count()
    called_count    = Token.objects.filter(date=today, status='called').count()
    completed_count = Token.objects.filter(date=today, status='completed').count()

    active_token = Token.objects.filter(
        user=request.user, date=today, status__in=['waiting','called']
    ).first()

    notifications = list(
        Notification.objects.filter(user=request.user, is_read=False)
        .values('id','message','created_at')
    )
    for n in notifications:
        n['created_at'] = n['created_at'].strftime('%I:%M %p')

    return JsonResponse({
        'current_token':  qs.current_token,
        'waiting_count':  waiting_count,
        'called_count':   called_count,
        'completed_count': completed_count,
        'is_open':        qs.is_open,
        'active_token': {
            'number':       active_token.token_number,
            'code':         active_token.token_code,
            'status':       active_token.status,
            'position':     active_token.position_in_queue,
            'service_type': active_token.service_type,
        } if active_token else None,
        'notifications':        notifications,
        'unread_notifications': len(notifications),
    })


@login_required
def mark_notifications_read(request):
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return JsonResponse({'success': True})


@login_required
def token_history_view(request):
    tokens = Token.objects.filter(user=request.user).order_by('-booked_at')
    data = [{
        'number':       t.token_number,
        'code':         t.token_code,
        'service_type': t.service_type,
        'status':       t.status,
        'date':         t.date.strftime('%b %d, %Y'),
        'booked_at':    t.booked_at.strftime('%I:%M %p'),
    } for t in tokens]
    return JsonResponse({'tokens': data})


# ── ADMIN ─────────────────────────────────────────────────────────────────────

@login_required
@user_passes_test(is_admin)
def admin_dashboard_view(request):
    today   = timezone.now().date()
    qs      = get_or_create_queue_settings()
    tokens  = Token.objects.filter(date=today).select_related('user').order_by('token_number')
    counters = ServiceCounter.objects.filter(is_active=True)

    stats = {
        'total':     tokens.count(),
        'waiting':   tokens.filter(status='waiting').count(),
        'called':    tokens.filter(status='called').count(),
        'completed': tokens.filter(status='completed').count(),
        'cancelled': tokens.filter(status='cancelled').count(),
    }

    return render(request, 'admin_dashboard.html', {
        'queue_settings': qs,
        'tokens':   tokens,
        'stats':    stats,
        'counters': counters,
    })


@login_required
@user_passes_test(is_admin)
@require_POST
def call_next_token(request):
    today = timezone.now().date()
    qs    = get_or_create_queue_settings()

    next_token = Token.objects.filter(date=today, status='waiting').order_by('token_number').first()
    if not next_token:
        return JsonResponse({'success': False, 'error': 'No waiting tokens'})

    next_token.status   = 'called'
    next_token.called_at = timezone.now()
    next_token.save()

    qs.current_token = next_token.token_number
    qs.save()

    Notification.objects.create(
        user=next_token.user,
        message=f'🔔 Token #{next_token.token_number} is now being called! Please proceed to the counter.',
        token=next_token
    )

    return JsonResponse({
        'success': True,
        'token': {
            'number':       next_token.token_number,
            'code':         next_token.token_code,
            'user':         next_token.user.get_full_name() or next_token.user.username,
            'service_type': next_token.service_type,
        }
    })


@login_required
@user_passes_test(is_admin)
@require_POST
def complete_token(request, token_id):
    token = get_object_or_404(Token, id=token_id)
    token.status       = 'completed'
    token.completed_at = timezone.now()
    token.save()

    Notification.objects.create(
        user=token.user,
        message=f'✅ Token #{token.token_number} service completed. Thank you!',
        token=token
    )
    return JsonResponse({'success': True})


@login_required
@user_passes_test(is_admin)
@require_POST
def reset_queue(request):
    today = timezone.now().date()
    qs    = get_or_create_queue_settings()
    qs.current_token       = 0
    qs.daily_token_counter = 0
    qs.save()
    Token.objects.filter(date=today, status='waiting').update(status='cancelled')
    return JsonResponse({'success': True})


@login_required
@user_passes_test(is_admin)
@require_POST
def toggle_queue(request):
    qs = get_or_create_queue_settings()
    qs.is_open = not qs.is_open
    qs.save()
    return JsonResponse({'success': True, 'is_open': qs.is_open})


@login_required
@user_passes_test(is_admin)
def admin_tokens_api(request):
    today  = timezone.now().date()
    qs     = get_or_create_queue_settings()
    tokens = Token.objects.filter(date=today).select_related('user').order_by('token_number')

    data = [{
        'id':           t.id,
        'number':       t.token_number,
        'code':         t.token_code,
        'user':         t.user.get_full_name() or t.user.username,
        'email':        t.user.email,
        'service_type': t.service_type,
        'status':       t.status,
        'booked_at':    t.booked_at.strftime('%I:%M %p'),
        'called_at':    t.called_at.strftime('%I:%M %p') if t.called_at else None,
    } for t in tokens]

    stats = {
        'total':     tokens.count(),
        'waiting':   tokens.filter(status='waiting').count(),
        'called':    tokens.filter(status='called').count(),
        'completed': tokens.filter(status='completed').count(),
    }

    return JsonResponse({
        'tokens':        data,
        'stats':         stats,
        'current_token': qs.current_token,
        'is_open':       qs.is_open,
    })
