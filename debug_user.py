import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'veterinaria_config.settings')
django.setup()

from django.contrib.auth.models import User

username = "Dani"
try:
    user = User.objects.get(username__iexact=username)
    print(f"User found: {user.username}")
    print(f"Is active: {user.is_active}")
    print(f"Is staff: {user.is_staff}")
    print(f"Is superuser: {user.is_superuser}")
    
    # Reset password
    user.set_password("veterinaria123")
    user.save()
    print("Password reset to: veterinaria123")
    
except User.DoesNotExist:
    print(f"User '{username}' not found. Listing all users:")
    for u in User.objects.all():
        print(f"- {u.username}")
