from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class ServiceCounter(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Token(models.Model):
    STATUS_CHOICES = [
        ('waiting', 'Waiting'),
        ('called', 'Called'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tokens')
    token_number = models.IntegerField()
    token_code = models.CharField(max_length=20, unique=True)
    service_type = models.CharField(max_length=100, default='General Service')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='waiting')
    booked_at = models.DateTimeField(default=timezone.now)
    called_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    counter = models.ForeignKey(ServiceCounter, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField(default=timezone.now)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['token_number']

    def __str__(self):
        return f"Token #{self.token_number} - {self.user.get_full_name() or self.user.username}"

    @property
    def position_in_queue(self):
        return Token.objects.filter(
            status='waiting',
            date=self.date,
            token_number__lt=self.token_number
        ).count() + 1


class QueueSettings(models.Model):
    current_token = models.IntegerField(default=0)
    daily_token_counter = models.IntegerField(default=0)
    date = models.DateField(default=timezone.now, unique=True)
    is_open = models.BooleanField(default=True)
    service_message = models.CharField(max_length=200, blank=True, default='')

    def __str__(self):
        return f"Queue Settings - {self.date}"


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    token = models.ForeignKey(Token, on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
