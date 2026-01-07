"""
WSGI config for heartmatch project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'heartmatch.settings')

application = get_wsgi_application()
