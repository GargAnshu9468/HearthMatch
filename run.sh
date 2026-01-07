#!/bin/bash

echo "💕 HeartMatch Dating Platform Setup"
echo "===================================="
echo

# Check Python
python3 --version || { echo "Python is not installed!"; exit 1; }

# Initialize git if not already
if [ ! -d ".git" ]; then
    echo "Initializing git..."
    git init
    git remote add origin https://github.com/GargAnshu9468/HearthMatch.git
    echo "Git initialized and remote added."
fi

# Pull latest changes
echo "Checking for updates..."
git pull origin main

# Create virtual environment if not already
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
python3 -m pip install --upgrade pip >/dev/null 2>&1

# Install project requirements
echo "Installing dependencies..."
python3 -m pip install -r requirements.txt >/dev/null 2>&1

# Run migrations
echo "Running migrations..."
python3 manage.py makemigrations >/dev/null 2>&1
python3 manage.py migrate >/dev/null 2>&1

# Collect static files
echo "Collecting static files..."
python3 manage.py collectstatic --noinput

# Create superuser if not exists
echo "Initializing admin user..."
python3 manage.py initadmin

echo
echo "Setup complete!"
echo "Happy matching! 💕"
echo

# Start server
echo "Starting server..."
python3 manage.py runserver 127.0.0.1:8000 &
SERVER_PID=$!

# Wait a few seconds
sleep 5

# Open browser (Linux + Mac support)
if command -v xdg-open >/dev/null; then
  xdg-open http://127.0.0.1:8000
elif command -v open >/dev/null; then
  open http://127.0.0.1:8000
fi

wait $SERVER_PID
