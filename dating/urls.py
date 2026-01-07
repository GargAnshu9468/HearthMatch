from django.urls import path
from . import views

urlpatterns = [
    # Landing and auth
    path('', views.landing_page, name='landing'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Main app
    path('home/', views.home, name='home'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    
    # Matching
    path('like/<str:username>/', views.like_user, name='like_user'),
    path('pass/<str:username>/', views.pass_user, name='pass_user'),
    path('matches/', views.matches_list, name='matches'),
    path('likes/', views.likes_received, name='likes_received'),
    
    # Messaging
    path('chat/<str:username>/', views.chat, name='chat'),
    
    # Photos
    path('photos/upload/', views.upload_photos, name='upload_photos'),
    path('photos/delete/<int:photo_id>/', views.delete_photo, name='delete_photo'),
    
    # Actions
    path('block/<str:username>/', views.block_user, name='block_user'),
]
