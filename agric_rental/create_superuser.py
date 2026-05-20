
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agric_rental.settings')
django.setup()

from django.contrib.auth.models import User

username = 'admin'
email = 'admin@example.com'
password = 'admin1234'

try:
    user = User.objects.get(username=username)
    user.set_password(password)
    user.save()
    print(f'Superuser password updated successfully!')
except User.DoesNotExist:
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f'Superuser created successfully!')

print(f'Username: {username}')
print(f'Password: {password}')
