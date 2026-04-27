import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','blogicum.settings')
import django
django.setup()
from django.test import Client
from django.contrib.auth import get_user_model
User = get_user_model()
u, created = User.objects.get_or_create(username='debugtestuser')
client = Client()
client.force_login(u)
resp = client.get('/profile/edit/')
print('STATUS', resp.status_code)
print('HAS CONTEXT', bool(resp.context))
print('FORM', resp.context.get('form') if resp.context else 'NOCTX')
print('CONTENT_SNIPPET')
print(resp.content.decode()[:800])
