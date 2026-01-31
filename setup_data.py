import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from django.contrib.auth.models import User
from academy.models import Coach, Batch, Player

# Reset Admin Password
try:
    user = User.objects.get(username='admin')
    user.set_password('admin')
    user.save()
    print("Admin password reset to 'admin'")
except User.DoesNotExist:
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print("Admin user created with password 'admin'")

# Ensure Academy user
try:
    academy = User.objects.get(username='academy')
    academy.set_password('academy123')
    academy.save()
    print("Academy user password reset to 'academy123'")
except User.DoesNotExist:
    User.objects.create_user('academy', 'academy@example.com', 'academy123')
    print("Academy user created with password 'academy123'")

# Create Sample Data
if not Coach.objects.exists():
    coach1 = Coach.objects.create(name="John Doe", phone="1234567890", experience=10)
    coach2 = Coach.objects.create(name="Jane Smith", phone="0987654321", experience=8)
    
    batch1 = Batch.objects.create(batch_name="Morning Batch", timing="06:00 AM - 08:00 AM", coach=coach1)
    batch2 = Batch.objects.create(batch_name="Evening Batch", timing="05:00 PM - 07:00 PM", coach=coach2)
    
    # Ages calculation for 2025/2026 context
    # U12: Born after 2014
    # U19: Born after 2007
    
    Player.objects.create(name="Alice (U12)", date_of_birth=date(2015, 5, 15), batch=batch1, development_phase="Beginner")
    Player.objects.create(name="Bob (U19)", date_of_birth=date(2010, 8, 20), batch=batch1, development_phase="Intermediate")
    Player.objects.create(name="Charlie (U19)", date_of_birth=date(2008, 1, 10), batch=batch2, development_phase="Advanced")
    Player.objects.create(name="David (U12)", date_of_birth=date(2016, 12, 1), batch=batch2, development_phase="Beginner")
    Player.objects.create(name="Eve (Senior)", date_of_birth=date(2000, 3, 15), batch=batch2, development_phase="Elite")
    
    print("Sample data created.")
else:
    print("Sample data already exists.")
