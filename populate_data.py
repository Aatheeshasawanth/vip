import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from academy.models import Coach, Batch, Player

def populate():
    # Create Coaches
    coach1, _ = Coach.objects.get_or_create(name="John Doe", phone="1234567890", experience=10)
    coach2, _ = Coach.objects.get_or_create(name="Jane Smith", phone="0987654321", experience=8)

    # Create Batches
    batch1, _ = Batch.objects.get_or_create(batch_name="Morning Batch", timing="6:00 AM - 8:00 AM", coach=coach1)
    batch2, _ = Batch.objects.get_or_create(batch_name="Evening Batch", timing="5:00 PM - 7:00 PM", coach=coach2)

    # Create Players
    players_data = [
        {"name": "Alice (U12 Beginner)", "dob": date(2015, 5, 15), "batch": batch1, "phase": "Beginner"},
        {"name": "Bob (U12 Intermediate)", "dob": date(2014, 8, 20), "batch": batch1, "phase": "Intermediate"},
        {"name": "Charlie (U19 Advanced)", "dob": date(2008, 3, 10), "batch": batch2, "phase": "Advanced"},
        {"name": "David (U19 Elite)", "dob": date(2007, 11, 25), "batch": batch2, "phase": "Elite"},
        {"name": "Eve (Senior)", "dob": date(2000, 1, 1), "batch": batch2, "phase": "Elite"},
    ]

    for p_data in players_data:
        player, created = Player.objects.get_or_create(name=p_data["name"], defaults={
            "date_of_birth": p_data["dob"],
            "batch": p_data["batch"],
            "development_phase": p_data["phase"]
        })
        if created:
            print(f"Created player: {player.name}")
        else:
            print(f"Player already exists: {player.name}")

if __name__ == '__main__':
    populate()
