"""
AI/ML Matching Algorithm for HeartMatch Dating Platform
Uses scikit-learn for compatibility scoring based on multiple factors
"""
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from django.db.models import Q


class MatchingAlgorithm:
    """
    AI-powered matching algorithm that calculates compatibility scores
    based on personality traits, interests, and preferences
    """
    
    def __init__(self):
        # Weights for different matching factors
        self.weights = {
            'personality': 0.35,
            'interests': 0.30,
            'preferences': 0.20,
            'demographics': 0.15,
        }
    
    def calculate_compatibility(self, profile1, profile2):
        """
        Calculate overall compatibility score between two profiles
        Returns a score between 0 and 100
        """
        scores = {
            'personality': self._personality_similarity(profile1, profile2),
            'interests': self._interest_similarity(profile1, profile2),
            'preferences': self._preference_match(profile1, profile2),
            'demographics': self._demographic_similarity(profile1, profile2),
        }
        
        # Weighted sum
        total_score = sum(scores[factor] * self.weights[factor] 
                         for factor in scores)
        
        # Normalize to 0-100 scale
        return round(total_score * 100, 2)
    
    def _personality_similarity(self, profile1, profile2):
        """
        Calculate personality similarity using cosine similarity
        on the Big Five personality traits
        """
        vector1 = np.array(profile1.get_personality_vector()).reshape(1, -1)
        vector2 = np.array(profile2.get_personality_vector()).reshape(1, -1)
        
        similarity = cosine_similarity(vector1, vector2)[0][0]
        
        # Convert from [-1, 1] to [0, 1]
        return (similarity + 1) / 2
    
    def _interest_similarity(self, profile1, profile2):
        """
        Calculate interest similarity using Jaccard similarity
        """
        interests1 = set(profile1.get_interests_list())
        interests2 = set(profile2.get_interests_list())
        
        if not interests1 or not interests2:
            return 0.5  # Neutral score if no interests
        
        intersection = len(interests1.intersection(interests2))
        union = len(interests1.union(interests2))
        
        if union == 0:
            return 0.5
        
        return intersection / union
    
    def _preference_match(self, profile1, profile2):
        """
        Check if users match each other's preferences
        (gender, relationship goals)
        """
        score = 0.0
        checks = 0
        
        # Gender preference matching
        if profile1.looking_for and profile2.gender:
            checks += 1
            if (profile1.looking_for == 'B' or 
                profile1.looking_for == profile2.gender):
                score += 1
        
        if profile2.looking_for and profile1.gender:
            checks += 1
            if (profile2.looking_for == 'B' or 
                profile2.looking_for == profile1.gender):
                score += 1
        
        # Relationship goal matching
        if profile1.relationship_goal and profile2.relationship_goal:
            checks += 1
            if profile1.relationship_goal == profile2.relationship_goal:
                score += 1
            elif ('not_sure' in [profile1.relationship_goal, profile2.relationship_goal]):
                score += 0.5
        
        if checks == 0:
            return 0.5
        
        return score / checks
    
    def _demographic_similarity(self, profile1, profile2):
        """
        Calculate demographic similarity (education, occupation, location)
        """
        score = 0.0
        checks = 0
        
        # Education level similarity
        if profile1.education and profile2.education:
            checks += 1
            if profile1.education.lower() == profile2.education.lower():
                score += 1
            elif any(word in profile1.education.lower() and word in profile2.education.lower() 
                    for word in ['bachelor', 'master', 'phd', 'high school', 'college']):
                score += 0.5
        
        # Occupation similarity
        if profile1.occupation and profile2.occupation:
            checks += 1
            common_words = set(profile1.occupation.lower().split()) & set(profile2.occupation.lower().split())
            if common_words:
                score += min(len(common_words) / 3, 1.0)
        
        # Location proximity (same location = 1.0, different = 0.3)
        if profile1.location and profile2.location:
            checks += 1
            if profile1.location.lower() == profile2.location.lower():
                score += 1
            else:
                score += 0.3
        
        if checks == 0:
            return 0.5
        
        return score / checks
    
    def get_top_matches(self, user_profile, all_profiles, limit=20):
        """
        Get top N matches for a user based on compatibility scores
        Returns list of (profile, score) tuples sorted by score
        """
        matches = []
        
        for profile in all_profiles:
            if profile.id == user_profile.id:
                continue
            
            score = self.calculate_compatibility(user_profile, profile)
            matches.append((profile, score))
        
        # Sort by score descending
        matches.sort(key=lambda x: x[1], reverse=True)
        
        return matches[:limit]
    
    def filter_compatible_profiles(self, user_profile, queryset):
        """
        Filter profiles based on basic compatibility criteria
        """
        filters = Q()
        
        # Gender preference filtering
        if user_profile.looking_for and user_profile.looking_for != 'B':
            filters &= Q(gender=user_profile.looking_for)
        
        # Age range (±10 years) if date_of_birth exists
        if user_profile.date_of_birth:
            from datetime import date, timedelta
            user_age = (date.today() - user_profile.date_of_birth).days // 365
            min_age_date = date.today() - timedelta(days=(user_age + 10) * 365)
            max_age_date = date.today() - timedelta(days=max(18, user_age - 10) * 365)
            filters &= Q(date_of_birth__range=[min_age_date, max_age_date])
        
        return queryset.filter(filters)


# Initialize algorithm instance
matching_algorithm = MatchingAlgorithm()
