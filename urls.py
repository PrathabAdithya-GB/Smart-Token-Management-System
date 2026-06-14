from django.contrib import admin
from django.urls import path
from token_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # User
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('book-token/', views.book_token, name='book_token'),
    path('cancel-token/<int:token_id>/', views.cancel_token, name='cancel_token'),
    path('queue-status/', views.queue_status_api, name='queue_status'),
    path('token-history/', views.token_history_view, name='token_history'),
    path('mark-notifications-read/', views.mark_notifications_read, name='mark_notifications_read'),

    # Admin
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin/call-next/', views.call_next_token, name='call_next_token'),
    path('admin/complete-token/<int:token_id>/', views.complete_token, name='complete_token'),
    path('admin/reset-queue/', views.reset_queue, name='reset_queue'),
    path('admin/toggle-queue/', views.toggle_queue, name='toggle_queue'),
    path('admin/tokens-api/', views.admin_tokens_api, name='admin_tokens_api'),
]
