from django.db import models
from datetime import date

class Coach(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    experience = models.IntegerField()

    def __str__(self):
        return self.name


class Batch(models.Model):
    batch_name = models.CharField(max_length=50)
    timing = models.CharField(max_length=50)
    coach = models.ForeignKey(Coach, on_delete=models.CASCADE)

    def __str__(self):
        return self.batch_name


class AcademySettings(models.Model):
    current_year = models.IntegerField(default=date.today().year, help_text="The reference year for age calculation (Badminton Year)")

    def __str__(self):
        return f"Settings (Year: {self.current_year})"

    @classmethod
    def get_current_year(cls):
        obj, created = cls.objects.get_or_create(pk=1, defaults={'current_year': date.today().year})
        return obj.current_year

class Player(models.Model):
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True)
    DEVELOPMENT_PHASES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
        ('Elite', 'Elite'),
    ]
    development_phase = models.CharField(max_length=20, choices=DEVELOPMENT_PHASES, default='Beginner')

    def __str__(self):
        return self.name

    @property
    def age(self):
        current_year = AcademySettings.get_current_year()
        return current_year - self.date_of_birth.year

    @property
    def category(self):
        if self.age < 12:
            return "Under 12"
        elif self.age < 19:
            return "Under 19"
        else:
            return "Senior"


class Attendance(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    present = models.BooleanField(default=True)

class Match(models.Model):
    MATCH_TYPES = [
        ('singles', 'Singles'),
        ('doubles', 'Doubles'),
    ]
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    match_type = models.CharField(max_length=10, choices=MATCH_TYPES)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='scheduled')
    start_time = models.DateTimeField(auto_now_add=True)
    court = models.CharField(max_length=50, blank=True, default='')
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True)
    current_score_team1 = models.IntegerField(default=0)
    current_score_team2 = models.IntegerField(default=0)
    sets = models.JSONField(default=list)

    def __str__(self):
        return f"{self.get_match_type_display()} ({self.get_status_display()})"

class MatchPlayer(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='participants')
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    team = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"{self.player.name} - Team {self.team}"

class Parent(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, default='')
    email = models.EmailField(blank=True, default='')
    players = models.ManyToManyField(Player, related_name='parents')

    def __str__(self):
        return self.name

class Payment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue'),
    ]
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    paid_on = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.player.name} - {self.amount} - {self.get_status_display()}"

class ProgressReport(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    date = models.DateField()
    summary = models.TextField()

    def __str__(self):
        return f"{self.player.name} - {self.date}"

class CoachFeedback(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    coach = models.ForeignKey(Coach, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    comment = models.TextField()

    def __str__(self):
        return f"{self.player.name} - {self.coach.name}"

class ClassSession(models.Model):
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.batch.batch_name} - {self.date}"

class Drill(models.Model):
    LEVEL_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
        ('Elite', 'Elite'),
    ]
    CATEGORY_CHOICES = [
        ('footwork', 'Footwork'),
        ('strokes', 'Strokes'),
        ('defense', 'Defense'),
        ('net_play', 'Net Play'),
        ('singles_tactics', 'Singles Tactics'),
        ('doubles_tactics', 'Doubles Tactics'),
    ]
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True, default='')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='Beginner')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    created_by = models.ForeignKey(Coach, on_delete=models.SET_NULL, null=True, blank=True)
    cover_video_url = models.URLField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class DrillStep(models.Model):
    drill = models.ForeignKey(Drill, on_delete=models.CASCADE, related_name='steps')
    order = models.PositiveIntegerField()
    title = models.CharField(max_length=150)
    instruction = models.TextField(blank=True, default='')
    video_url = models.URLField(blank=True, default='')
    duration_seconds = models.PositiveIntegerField(default=0)
    reps_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.drill.title} - {self.title}"

class FavoriteDrill(models.Model):
    coach = models.ForeignKey(Coach, on_delete=models.CASCADE)
    drill = models.ForeignKey(Drill, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('coach', 'drill')

    def __str__(self):
        return f"{self.coach.name} ♥ {self.drill.title}"

class Playlist(models.Model):
    name = models.CharField(max_length=150)
    coach = models.ForeignKey(Coach, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True)
    players = models.ManyToManyField(Player, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class PlaylistItem(models.Model):
    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE, related_name='items')
    drill = models.ForeignKey(Drill, on_delete=models.CASCADE)
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.playlist.name} - {self.drill.title}"
