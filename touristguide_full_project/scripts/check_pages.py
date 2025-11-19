import os
import sys
# Ensure project root is on sys.path so Django settings package can be imported
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'touristguide.settings')
import django
django.setup()
from django.test import Client

c = Client()
paths = ['/', '/chatbot/']
for p in paths:
    r = c.get(p)
    print('---', p, 'STATUS', r.status_code)
    s = r.content.decode('utf-8', 'replace')
    print(s[:1200].replace('\n', '\\n'))
