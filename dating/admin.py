from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Profile, Match, Message, Like, Block, Photo


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'is_profile_complete', 'is_staff', 'date_joined']
    list_filter = ['is_profile_complete', 'is_staff', 'is_active']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Profile Status', {'fields': ('is_profile_complete',)}),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'gender', 'looking_for', 'location', 'relationship_goal', 'created_at']
    list_filter = ['gender', 'looking_for', 'relationship_goal']
    search_fields = ['user__username', 'user__email', 'location', 'occupation']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['user1', 'user2', 'status', 'compatibility_score', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['user1__username', 'user2__username']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'match', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['sender__username', 'content']
    readonly_fields = ['created_at']


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'liked_user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'liked_user__username']
    readonly_fields = ['created_at']


@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ['user', 'blocked_user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'blocked_user__username']
    readonly_fields = ['created_at']


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['profile', 'caption', 'uploaded_at']
    list_filter = ['uploaded_at']
    search_fields = ['profile__user__username', 'caption']
    readonly_fields = ['uploaded_at']
