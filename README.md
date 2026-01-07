# 💕 HeartMatch - AI-Powered Dating Platform

![HeartMatch Banner](https://img.shields.io/badge/Django-5.0-green) ![Python](https://img.shields.io/badge/Python-3.11+-blue) ![AI](https://img.shields.io/badge/AI-Powered-red)

A beautiful, modern, and feature-rich dating website built with Django, featuring AI/ML-powered intelligent matchmaking that analyzes personality traits, interests, and preferences to find perfect matches.

## ✨ Features

### 🎯 Core Features
- **AI-Powered Matching Algorithm**: Advanced ML-based compatibility scoring using:
  - Personality trait analysis (Big Five: Extroversion, Openness, Conscientiousness, Agreeableness, Emotional Stability)
  - Interest similarity matching (Jaccard similarity)
  - Preference-based filtering (gender, relationship goals)
  - Demographic compatibility
  
- **User Authentication & Profiles**
  - Secure registration and login
  - Comprehensive profile creation with photo uploads
  - Multiple personality trait sliders for better matching
  - Bio, interests, occupation, education, and more

- **Smart Discovery System**
  - Browse AI-curated matches with compatibility scores
  - Like/Pass functionality with instant feedback
  - Match detection when mutual likes occur
  - Real-time match notifications

- **Messaging System**
  - Real-time chat with matched users
  - Message read status tracking
  - Unread message indicators
  - Clean, intuitive chat interface

- **Match Management**
  - View all your matches in one place
  - See compatibility scores for each match
  - Quick access to profiles and chats
  - Track conversation history

### 🎨 Beautiful UI/UX
- **Unique Coral & Purple Aesthetic**: A bold, romantic design that stands out
- **Smooth Animations**: Floating cards, heart beats, fade effects
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Modern Typography**: Elegant Playfair Display for headers, clean DM Sans for body
- **Intuitive Navigation**: Easy-to-use interface with clear visual hierarchy

### 🔒 Additional Features
- User blocking system
- Photo gallery management
- Profile view tracking
- Likes received page
- Admin panel for management
- SQLite database (easily switchable to PostgreSQL)

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip (Python package installer)

### Run

**For Windows**
- Run `run.bat`

**For Linux/Mac**
- Run `run.sh`

### Access the application
- Main website: http://localhost:8000/
- Admin panel: http://localhost:8000/admin/

## 📁 Project Structure

```
heartmatch_dating/
├── heartmatch/                 # Project configuration
│   ├── settings.py            # Django settings
│   ├── urls.py                # URL routing
│   ├── wsgi.py                # WSGI config
│   └── asgi.py                # ASGI config
├── dating/                    # Main dating app
│   ├── models.py              # Database models (User, Profile, Match, Message, etc.)
│   ├── views.py               # View logic
│   ├── urls.py                # App URLs
│   ├── forms.py               # Django forms
│   ├── admin.py               # Admin configuration
│   ├── matching.py            # AI matching algorithm
│   └── migrations/            # Database migrations
├── templates/                 # HTML templates
│   ├── dating/
│   │   ├── base.html         # Base template
│   │   ├── landing.html      # Landing page
│   │   ├── home.html         # Discover matches
│   │   ├── profile.html      # User profile view
│   │   ├── edit_profile.html # Edit profile
│   │   ├── matches.html      # Matches list
│   │   ├── chat.html         # Messaging
│   │   ├── likes_received.html
│   │   └── upload_photos.html
│   └── registration/
│       ├── login.html
│       └── register.html
├── static/                    # Static files
│   ├── css/
│   │   ├── style.css         # Main stylesheet
│   │   └── auth.css          # Auth pages styles
│   └── js/
│       └── main.js           # JavaScript
├── media/                     # User uploads (created automatically)
│   ├── profile_pics/
│   └── photos/
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## 🧠 AI Matching Algorithm

The AI-powered matching algorithm calculates compatibility based on:

### 1. Personality Similarity (35%)
Uses cosine similarity on Big Five personality traits:
- Extroversion (outgoing vs reserved)
- Openness (creative vs traditional)
- Conscientiousness (organized vs spontaneous)
- Agreeableness (friendly vs competitive)
- Emotional Stability (calm vs sensitive)

### 2. Interest Matching (30%)
Calculates Jaccard similarity between user interests

### 3. Preference Matching (20%)
- Gender preference compatibility
- Relationship goal alignment
- Mutual preference check

### 4. Demographic Similarity (15%)
- Location proximity
- Education level compatibility
- Occupation/career similarity

**Result**: A comprehensive compatibility score from 0-100%

## 📱 User Journey

1. **Landing Page** → Beautiful hero section with features
2. **Register/Login** → Secure authentication
3. **Complete Profile** → Add photos, bio, interests, personality traits
4. **Discover** → Browse AI-curated matches with compatibility scores
5. **Like/Pass** → Swipe-style interaction
6. **Match** → Get notified when it's a mutual match
7. **Chat** → Start messaging with your matches
8. **Connect** → Build meaningful relationships

## 🎨 Design Philosophy

HeartMatch features a **romantic coral and deep purple color scheme** that creates:
- Warmth and passion (coral tones)
- Trust and depth (purple accents)
- Modern sophistication (clean layouts)
- Emotional connection (smooth animations)

The UI uses:
- **Playfair Display**: Elegant serif for headlines and emotional impact
- **DM Sans**: Clean sans-serif for readability
- **Gradient overlays**: Subtle depth and visual interest
- **Floating animations**: Lively, engaging interactions
- **Smooth transitions**: Polished, professional feel

## 🛠️ Technology Stack

- **Backend**: Django 5.0
- **Database**: SQLite (default), easily switchable to PostgreSQL/MySQL
- **AI/ML**: scikit-learn, NumPy, Pandas
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Styling**: Custom CSS with modern design patterns
- **Icons**: Font Awesome 6.5
- **Fonts**: Google Fonts (Playfair Display, DM Sans)

## 📊 Database Models

### User (Extended Django User)
- Username, email, password
- Profile completion status

### Profile
- Personal info (bio, date of birth, gender, height)
- Location, occupation, education
- Preferences (looking for, relationship goal)
- Interests (comma-separated)
- Personality traits (Big Five scores 1-10)
- Profile picture

### Match
- User pair (user1, user2)
- Status (pending, liked, matched, rejected)
- Compatibility score
- Timestamps

### Message
- Match reference
- Sender
- Content
- Read status
- Timestamp

### Like
- User who likes
- Liked user
- Timestamp

### Block
- User who blocks
- Blocked user
- Timestamp

### Photo
- Profile reference
- Image
- Caption
- Upload timestamp

## 🔐 Security Features

- CSRF protection enabled
- Password validation
- User authentication required for all app features
- Secure file upload handling
- SQL injection protection (Django ORM)
- XSS protection

## 🎯 Admin Panel

Access the admin panel at `/admin/` to:
- Manage users and profiles
- View and moderate matches
- Monitor messages
- Analyze user statistics
- Handle reported content
- Configure site settings

## 🎨 Customization

### Change Color Scheme
Edit `/static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary: #FF6B9D;        /* Main accent color */
    --secondary: #6366F1;       /* Secondary accent */
    --accent: #FEC6DF;          /* Light accent */
    /* ... more colors ... */
}
```

### Modify Matching Weights
Edit `/dating/matching.py` in the `MatchingAlgorithm` class:
```python
self.weights = {
    'personality': 0.35,    # Personality trait weight
    'interests': 0.30,      # Interest similarity weight
    'preferences': 0.20,    # Preference match weight
    'demographics': 0.15,   # Demographics weight
}
```

## 📈 Future Enhancements

Potential features to add:
- [ ] Real-time chat with WebSockets
- [ ] Video chat integration
- [ ] Advanced search filters
- [ ] User verification system
- [ ] Premium membership tiers
- [ ] Push notifications
- [ ] Social media integration
- [ ] Events and activities
- [ ] Success stories page
- [ ] Mobile apps (iOS/Android)
- [ ] Machine learning model retraining based on successful matches
- [ ] Location-based matching with maps
- [ ] Icebreaker questions
- [ ] Profile verification badges

## 📝 License

This project is provided as-is for educational and personal use.

## 🤝 Contributing

This is a demonstration project. Feel free to fork and customize for your own needs!

## 💡 Tips for Best Results

1. **Complete Your Profile**: More information = better matches
2. **Upload Multiple Photos**: Show different aspects of your personality
3. **Be Honest with Personality Traits**: Honest scores lead to better compatibility
4. **Add Detailed Interests**: More interests = more common ground
5. **Update Regularly**: Keep your profile fresh and engaging
6. **Be Active**: Regular activity increases match quality
7. **Start Conversations**: Don't wait - reach out to your matches!

## 🎉 Getting Started Guide

### For New Users:
1. Create an account on the registration page
2. Complete your profile with accurate information
3. Upload a profile picture and additional photos
4. Fill out personality trait sliders honestly
5. Add your interests, occupation, and bio
6. Start browsing matches on the Discover page
7. Like profiles you're interested in
8. Wait for mutual matches
9. Start chatting with your matches!

### For Testing:
1. Create multiple test accounts with different profiles
2. Try different personality traits to see matching variations
3. Test the like/match flow
4. Try the messaging system
5. Explore the admin panel

---

**Made with 💕**

*Find your perfect match with AI-powered compatibility!*
