from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
    # Authentication
    path('auth/register/', views.register, name='register'),
    path('auth/login/', views.login, name='login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', views.profile, name='profile'),
    
    # E-Waste Requests
    path('ewaste-requests/', views.EWasteRequestListCreateView.as_view(), name='ewaste-request-list-create'),
    path('ewaste-requests/<int:pk>/', views.EWasteRequestDetailView.as_view(), name='ewaste-request-detail'),
    
    # Admin endpoints
    path('admin/requests/', views.admin_requests, name='admin-requests'),
    
    # Notifications
    path('notifications/', views.NotificationListCreateView.as_view(), name='notification-list'),
    path('notifications/<int:notification_id>/read/', views.mark_notification_read, name='mark-notification-read'),
]



