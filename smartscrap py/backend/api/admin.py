from django.contrib import admin
from .models import User, EWasteRequest, Notification


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'role', 'phone', 'is_active']
    list_filter = ['role', 'is_active']
    search_fields = ['username', 'email']


@admin.register(EWasteRequest)
class EWasteRequestAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'device_type', 'brand', 'status', 'pickup_date', 'created_at']
    list_filter = ['status', 'condition', 'created_at']
    search_fields = ['user__username', 'device_type', 'brand']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'message', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['user__username', 'message']



