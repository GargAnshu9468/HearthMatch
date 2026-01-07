from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class User(AbstractUser):
    """Extended User model"""
    email = models.EmailField(unique=True)
    is_profile_complete = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username


class Profile(models.Model):
    """User profile with matching attributes"""
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
        ('P', 'Prefer not to say'),
    ]
    
    LOOKING_FOR_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('B', 'Both'),
        ('O', 'Other'),
    ]
    
    RELATIONSHIP_CHOICES = [
        ('serious', 'Serious Relationship'),
        ('casual', 'Casual Dating'),
        ('friendship', 'Friendship'),
        ('not_sure', 'Not Sure Yet'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    looking_for = models.CharField(max_length=1, choices=LOOKING_FOR_CHOICES, blank=True)
    location = models.CharField(max_length=100, blank=True)
    occupation = models.CharField(max_length=100, blank=True)
    education = models.CharField(max_length=100, blank=True)
    height = models.IntegerField(null=True, blank=True, help_text="Height in cm")
    relationship_goal = models.CharField(max_length=20, choices=RELATIONSHIP_CHOICES, blank=True)
    
    # Interests (stored as comma-separated values)
    interests = models.TextField(blank=True, help_text="Comma-separated interests")
    
    # Personality traits (1-10 scale)
    extroversion = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    openness = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    conscientiousness = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    agreeableness = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    emotional_stability = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    def get_interests_list(self):
        """Return interests as a list"""
        if self.interests:
            return [i.strip() for i in self.interests.split(',')]
        return []
    
    def get_personality_vector(self):
        """Return personality traits as a vector for ML matching"""
        return [
            self.extroversion,
            self.openness,
            self.conscientiousness,
            self.agreeableness,
            self.emotional_stability
        ]


class Photo(models.Model):
    """Additional photos for user profile"""
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='photos/')
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Photo for {self.profile.user.username}"


class Match(models.Model):
    """Stores matches between users"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('liked', 'Liked'),
        ('matched', 'Matched'),
        ('rejected', 'Rejected'),
    ]
    
    user1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches_sent')
    user2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches_received')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    compatibility_score = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('user1', 'user2')
        indexes = [
            models.Index(fields=['user1', 'status']),
            models.Index(fields=['user2', 'status']),
        ]
    
    def __str__(self):
        return f"Match: {self.user1.username} - {self.user2.username} ({self.status})"


class Message(models.Model):
    """Messages between matched users"""
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Message from {self.sender.username} at {self.created_at}"


class Like(models.Model):
    """Track likes between users"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes_given')
    liked_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes_received')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'liked_user')
    
    def __str__(self):
        return f"{self.user.username} likes {self.liked_user.username}"


class Block(models.Model):
    """Block users"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blocks_given')
    blocked_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blocks_received')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'blocked_user')
    
    def __str__(self):
        return f"{self.user.username} blocked {self.blocked_user.username}"
