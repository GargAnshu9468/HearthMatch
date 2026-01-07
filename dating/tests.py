from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Profile
from .matching import matching_algorithm

User = get_user_model()


class ProfileModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.profile = Profile.objects.create(
            user=self.user,
            bio='Test bio',
            interests='hiking, reading, cooking'
        )

    def test_profile_creation(self):
        self.assertEqual(self.profile.user.username, 'testuser')
        self.assertEqual(self.profile.bio, 'Test bio')

    def test_get_interests_list(self):
        interests = self.profile.get_interests_list()
        self.assertEqual(len(interests), 3)
        self.assertIn('hiking', interests)


class MatchingAlgorithmTest(TestCase):
    def setUp(self):
        # Create two users with profiles
        self.user1 = User.objects.create_user(username='user1', email='user1@test.com', password='pass')
        self.user2 = User.objects.create_user(username='user2', email='user2@test.com', password='pass')
        
        self.profile1 = Profile.objects.create(
            user=self.user1,
            gender='M',
            looking_for='F',
            interests='hiking, reading, music',
            extroversion=7,
            openness=8,
            conscientiousness=6,
            agreeableness=8,
            emotional_stability=7
        )
        
        self.profile2 = Profile.objects.create(
            user=self.user2,
            gender='F',
            looking_for='M',
            interests='hiking, cooking, music',
            extroversion=6,
            openness=9,
            conscientiousness=7,
            agreeableness=7,
            emotional_stability=8
        )

    def test_compatibility_calculation(self):
        score = matching_algorithm.calculate_compatibility(self.profile1, self.profile2)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)

    def test_personality_similarity(self):
        similarity = matching_algorithm._personality_similarity(self.profile1, self.profile2)
        self.assertGreater(similarity, 0)
        self.assertLessEqual(similarity, 1)


class ViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        Profile.objects.create(user=self.user)

    def test_landing_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_login_redirect(self):
        response = self.client.get('/home/')
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_authenticated_home(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/home/')
        self.assertEqual(response.status_code, 200)
