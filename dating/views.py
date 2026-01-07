from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import User, Profile, Match, Message, Like, Block, Photo
from .forms import UserRegistrationForm, ProfileForm, MessageForm, PhotoUploadForm
from .matching import matching_algorithm


def landing_page(request):
    """Landing page for non-authenticated users"""
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'dating/landing.html')


def register(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create empty profile
            Profile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Welcome to HeartMatch! Please complete your profile.')
            return redirect('edit_profile')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'registration/register.html', {'form': form})


def user_login(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'registration/login.html')


def user_logout(request):
    """User logout"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('landing')


@login_required
def home(request):
    """Home/Dashboard page showing potential matches"""
    profile = get_object_or_404(Profile, user=request.user)

    # Check if profile is complete
    if not profile.gender or not profile.looking_for:
        messages.warning(request, 'Please complete your profile to see matches.')
        return redirect('edit_profile')

    # Users you have blocked
    blocked_users = Block.objects.filter(user=request.user) \
        .values_list('blocked_user_id', flat=True)

    # All other profiles (exclude self + blocked)
    all_profiles = Profile.objects.exclude(
        Q(user=request.user) | Q(user_id__in=blocked_users)
    ).select_related('user')

    # Filter compatible profiles via matching algorithm
    compatible_profiles = matching_algorithm.filter_compatible_profiles(
        profile, all_profiles
    )

    # Users you already liked
    liked_users = Like.objects.filter(user=request.user) \
        .values_list('liked_user_id', flat=True)

    # Users already matched with you
    matched_users = Match.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='matched'
    ).values_list('user1_id', 'user2_id')

    matched_user_ids = set()
    for u1, u2 in matched_users:
        matched_user_ids.add(u1 if u1 != request.user.id else u2)

    # Users you passed / rejected
    rejected_users = Match.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='rejected'
    ).values_list('user1_id', 'user2_id')

    rejected_ids = set()
    for u1, u2 in rejected_users:
        rejected_ids.add(u1 if u1 != request.user.id else u2)

    # Exclude liked + matched + rejected users
    compatible_profiles = compatible_profiles.exclude(
        Q(user_id__in=liked_users) |
        Q(user_id__in=matched_user_ids) |
        Q(user_id__in=rejected_ids)
    )

    # Get top matches with scores
    top_matches = matching_algorithm.get_top_matches(
        profile,
        compatible_profiles,
        limit=20
    )

    # Count active matches
    match_count = Match.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='matched'
    ).count()

    context = {
        'profile': profile,
        'matches': top_matches,
        'match_count': match_count,
    }

    return render(request, 'dating/home.html', context)


@login_required
def edit_profile(request):
    """Edit user profile"""
    profile = get_object_or_404(Profile, user=request.user)
    
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            request.user.is_profile_complete = True
            request.user.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    
    return render(request, 'dating/edit_profile.html', {'form': form, 'profile': profile})


@login_required
def profile_view(request, username):
    """View user profile"""
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)
    photos = Photo.objects.filter(profile=profile).order_by('-uploaded_at')
    
    # Calculate compatibility if viewing another user's profile
    compatibility_score = None
    if request.user != user:
        try:
            my_profile = Profile.objects.get(user=request.user)
            compatibility_score = matching_algorithm.calculate_compatibility(my_profile, profile)
        except Profile.DoesNotExist:
            pass
    
    # Check if already liked or matched
    is_liked = Like.objects.filter(user=request.user, liked_user=user).exists()
    is_matched = Match.objects.filter(
        Q(user1=request.user, user2=user) | Q(user1=user, user2=request.user),
        status='matched'
    ).exists()
    
    context = {
        'profile': profile,
        'photos': photos,
        'compatibility_score': compatibility_score,
        'is_liked': is_liked,
        'is_matched': is_matched,
        'is_own_profile': request.user == user,
    }
    
    return render(request, 'dating/profile.html', context)


@login_required
@require_POST
def like_user(request, username):
    """Like a user"""
    liked_user = get_object_or_404(User, username=username)
    
    if liked_user == request.user:
        return JsonResponse({'error': 'Cannot like yourself'}, status=400)
    
    # Create like
    like, created = Like.objects.get_or_create(user=request.user, liked_user=liked_user)
    
    # Check if mutual like exists
    mutual_like = Like.objects.filter(user=liked_user, liked_user=request.user).exists()
    
    is_match = False
    if mutual_like:
        # Create match
        match, created = Match.objects.get_or_create(
            user1=request.user if request.user.id < liked_user.id else liked_user,
            user2=liked_user if request.user.id < liked_user.id else request.user,
            defaults={'status': 'matched'}
        )
        if created or match.status != 'matched':
            match.status = 'matched'
            # Calculate compatibility score
            my_profile = Profile.objects.get(user=request.user)
            their_profile = Profile.objects.get(user=liked_user)
            match.compatibility_score = matching_algorithm.calculate_compatibility(my_profile, their_profile)
            match.save()
            is_match = True
    
    return JsonResponse({
        'success': True,
        'is_match': is_match,
        'message': "It's a match! 💕" if is_match else 'Liked!'
    })


@login_required
@require_POST
def pass_user(request, username):
    """Pass (skip) a user — mark relationship as rejected"""
    passed_user = get_object_or_404(User, username=username)

    if passed_user == request.user:
        return JsonResponse({'error': 'Cannot pass yourself'}, status=400)

    # Always store pair in sorted order to respect unique_together constraint
    u1, u2 = (
        (request.user, passed_user)
        if request.user.id < passed_user.id
        else (passed_user, request.user)
    )

    # Remove any like from current user to them
    Like.objects.filter(user=request.user, liked_user=passed_user).delete()

    # Either create or update the match as rejected
    match, _ = Match.objects.get_or_create(user1=u1, user2=u2)
    match.status = 'rejected'
    match.compatibility_score = 0.0
    match.save()

    return JsonResponse({'success': True, 'message': 'Passed'})


@login_required
def matches_list(request):
    """View all matches"""
    matches = Match.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='matched'
    ).select_related('user1__profile', 'user2__profile').order_by('-updated_at')
    
    match_data = []
    for match in matches:
        other_user = match.user2 if match.user1 == request.user else match.user1
        last_message = Message.objects.filter(match=match).order_by('-created_at').first()
        unread_count = Message.objects.filter(
            match=match,
            is_read=False
        ).exclude(sender=request.user).count()
        
        match_data.append({
            'match': match,
            'other_user': other_user,
            'other_profile': other_user.profile,
            'last_message': last_message,
            'unread_count': unread_count,
        })
    
    return render(request, 'dating/matches.html', {'matches': match_data})


@login_required
def chat(request, username):
    """Chat with a matched user"""
    other_user = get_object_or_404(User, username=username)
    
    # Get match
    match = Match.objects.filter(
        Q(user1=request.user, user2=other_user) | Q(user1=other_user, user2=request.user),
        status='matched'
    ).first()
    
    if not match:
        messages.error(request, 'You need to match with this user first.')
        return redirect('profile', username=username)
    
    # Mark messages as read
    Message.objects.filter(match=match, is_read=False).exclude(sender=request.user).update(is_read=True)
    
    # Handle message sending
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.match = match
            message.sender = request.user
            message.save()
            return redirect('chat', username=username)
    else:
        form = MessageForm()
    
    # Get all messages
    chat_messages = Message.objects.filter(match=match).select_related('sender').order_by('created_at')
    
    context = {
        'other_user': other_user,
        'other_profile': other_user.profile,
        'match': match,
        'messages': chat_messages,
        'form': form,
    }
    
    return render(request, 'dating/chat.html', context)


@login_required
def upload_photos(request):
    """Upload additional photos"""
    profile = get_object_or_404(Profile, user=request.user)
    
    if request.method == 'POST':
        form = PhotoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.profile = profile
            photo.save()
            messages.success(request, 'Photo uploaded successfully!')
            return redirect('upload_photos')
    else:
        form = PhotoUploadForm()
    
    photos = Photo.objects.filter(profile=profile).order_by('-uploaded_at')
    
    return render(request, 'dating/upload_photos.html', {
        'form': form,
        'photos': photos,
        'profile': profile
    })


@login_required
@require_POST
def delete_photo(request, photo_id):
    """Delete a photo"""
    photo = get_object_or_404(Photo, id=photo_id, profile__user=request.user)
    photo.delete()
    messages.success(request, 'Photo deleted successfully!')
    return redirect('upload_photos')


@login_required
def likes_received(request):
    """Users who liked you (excluding matched + rejected users)"""

    # --- Users already matched with you ---
    matched_users = Match.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='matched'
    ).values_list('user1_id', 'user2_id')

    matched_ids = set()
    for u1, u2 in matched_users:
        matched_ids.add(u1 if u1 != request.user.id else u2)

    # --- Users you rejected / passed ---
    rejected_users = Match.objects.filter(
        Q(user1=request.user) | Q(user2=request.user),
        status='rejected'
    ).values_list('user1_id', 'user2_id')

    rejected_ids = set()
    for u1, u2 in rejected_users:
        rejected_ids.add(u1 if u1 != request.user.id else u2)

    # --- Likes received BUT not matched & not rejected ---
    likes = Like.objects.filter(
        liked_user=request.user
    ).exclude(
        user_id__in=matched_ids
    ).exclude(
        user_id__in=rejected_ids
    ).select_related(
        'user__profile'
    ).order_by('-created_at')

    return render(request, 'dating/likes_received.html', {'likes': likes})


@login_required
@require_POST
def block_user(request, username):
    """Block a user"""
    blocked_user = get_object_or_404(User, username=username)
    
    if blocked_user == request.user:
        return JsonResponse({'error': 'Cannot block yourself'}, status=400)
    
    Block.objects.get_or_create(user=request.user, blocked_user=blocked_user)
    
    # Remove any matches
    Match.objects.filter(
        Q(user1=request.user, user2=blocked_user) | Q(user1=blocked_user, user2=request.user)
    ).delete()
    
    messages.success(request, f'You have blocked {blocked_user.username}.')
    return JsonResponse({'success': True, 'message': 'User blocked'})
