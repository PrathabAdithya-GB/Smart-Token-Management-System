from django.contrib import admin
from .models import Token, QueueSettings, Notification, ServiceCounter

@admin.register(Token)
class TokenAdmin(admin.ModelAdmin):
    list_display = ['token_number', 'token_code', 'user', 'service_type', 'status', 'booked_at', 'date']
    list_filter = ['status', 'date', 'service_type']
    search_fields = ['token_code', 'user__username', 'user__email']
    ordering = ['-date', 'token_number']

@admin.register(QueueSettings)
class QueueSettingsAdmin(admin.ModelAdmin):
    list_display = ['date', 'current_token', 'daily_token_counter', 'is_open']

@admin.register(ServiceCounter)
class ServiceCounterAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'message', 'is_read', 'created_at']
    list_filter = ['is_read']
