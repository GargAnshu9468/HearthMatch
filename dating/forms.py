from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Profile, Message, Photo


class UserRegistrationForm(UserCreationForm):
    """User registration form"""
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-input'})


class ProfileForm(forms.ModelForm):
    """Profile creation/edit form"""
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=False
    )
    
    class Meta:
        model = Profile
        fields = [
            'profile_picture', 'bio', 'date_of_birth', 'gender', 
            'looking_for', 'location', 'occupation', 'education', 
            'height', 'relationship_goal', 'interests',
            'extroversion', 'openness', 'conscientiousness',
            'agreeableness', 'emotional_stability'
        ]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell others about yourself...'}),
            'interests': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter interests separated by commas (e.g., hiking, reading, cooking)'}),
            'extroversion': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'openness': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'conscientiousness': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'agreeableness': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'emotional_stability': forms.NumberInput(attrs={'min': 1, 'max': 10}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field not in ['profile_picture']:
                self.fields[field].widget.attrs.update({'class': 'form-input'})


class MessageForm(forms.ModelForm):
    """Message form"""
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3, 
                'placeholder': 'Type your message...',
                'class': 'message-input'
            })
        }


class PhotoUploadForm(forms.ModelForm):
    """Photo upload form"""
    class Meta:
        model = Photo
        fields = ['image', 'caption']
        widgets = {
            'caption': forms.TextInput(attrs={'placeholder': 'Add a caption...', 'class': 'form-input'})
        }
