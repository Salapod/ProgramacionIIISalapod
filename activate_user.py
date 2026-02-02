import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'veterinaria_config.settings')
django.setup()

from django.contrib.auth.models import User

username = "Dani"
try:
    user = User.objects.get(username__iexact=username)
    user.is_active = True
    user.set_password("veterinaria123")
    user.save()
    print(f"User '{user.username}' is now ACTIVE and password set to 'veterinaria123'.")
    
except User.DoesNotExist:
    print(f"User '{username}' not found.")
