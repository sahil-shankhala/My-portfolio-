from django.db import models
from django.contrib.auth.models import User
import uuid

class RoleChoices(models.TextChoices):
    ADMIN = 'ADMIN', 'Admin / Sports Officer'
    COACH = 'COACH', 'Coach'
    PLAYER = 'PLAYER', 'Player / Athlete'
    ORGANIZER = 'ORGANIZER', 'Event Organizer'


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=RoleChoices.choices, default=RoleChoices.PLAYER)
    phone = models.CharField(max_length=20, blank=True, default='')
    avatar_url = models.CharField(max_length=500, blank=True, default='https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150')
    bio = models.TextField(blank=True, default='')
    date_of_birth = models.DateField(null=True, blank=True)
    emergency_contact = models.CharField(max_length=100, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Sport(models.Model):
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=50, default='Outdoor')
    description = models.TextField(blank=True, default='')
    icon = models.CharField(max_length=50, default='trophy')

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=120)
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE, related_name='teams')
    organization = models.ForeignKey('Organization', on_delete=models.SET_NULL, null=True, blank=True, related_name='teams')
    coach = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='coached_teams')
    captain = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='captained_teams')
    logo_url = models.CharField(max_length=500, blank=True, default='')
    wins = models.PositiveIntegerField(default=0)
    losses = models.PositiveIntegerField(default=0)
    draws = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.sport.name})"


class PlayerDetail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='player_detail')
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name='players')
    sport = models.ForeignKey(Sport, on_delete=models.SET_NULL, null=True, blank=True)
    position = models.CharField(max_length=100, default='All-Rounder')
    jersey_number = models.PositiveIntegerField(default=10)
    matches_played = models.PositiveIntegerField(default=0)
    runs_or_goals = models.PositiveIntegerField(default=0)
    wickets_or_assists = models.PositiveIntegerField(default=0)
    win_rate = models.DecimalField(max_digits=5, decimal_places=1, default=75.0)
    mvp_awards = models.PositiveIntegerField(default=0)
    fitness_score = models.PositiveIntegerField(default=90) # percentage
    blood_group = models.CharField(max_length=10, default='O+')
    height_cm = models.PositiveIntegerField(default=178)
    weight_kg = models.DecimalField(max_digits=5, decimal_places=1, default=70.0)
    achievements = models.TextField(blank=True, default='Campus League 2025 Best Performer')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Player: {self.user.get_full_name() or self.user.username} - #{self.jersey_number}"


class Tournament(models.Model):
    STATUS_CHOICES = [
        ('UPCOMING', 'Upcoming'),
        ('ONGOING', 'Ongoing'),
        ('COMPLETED', 'Completed'),
    ]
    title = models.CharField(max_length=200)
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE, related_name='tournaments')
    organizer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='organized_tournaments')
    start_date = models.DateField()
    end_date = models.DateField()
    venue = models.CharField(max_length=200)
    prize_pool = models.CharField(max_length=100, default='₹50,000 Trophy & Medals')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ONGOING')
    description = models.TextField(blank=True, default='')
    teams = models.ManyToManyField(Team, blank=True, related_name='tournaments')
    banner_url = models.CharField(max_length=500, blank=True, default='')

    def __str__(self):
        return f"{self.title} ({self.sport.name})"


class Match(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('LIVE', 'Live'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name='matches', null=True, blank=True)
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE, related_name='matches')
    team_a = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='home_matches')
    team_b = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_matches')
    match_date = models.DateTimeField()
    venue = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')
    
    # Score board fields
    score_team_a = models.CharField(max_length=100, default='0')
    score_team_b = models.CharField(max_length=100, default='0')
    current_detail = models.CharField(max_length=200, default='Match scheduled')
    winner = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name='won_matches')
    commentary = models.JSONField(default=list, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.team_a.name} vs {self.team_b.name} ({self.status})"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('PRESENT', 'Present'),
        ('ABSENT', 'Absent'),
        ('LATE', 'Late'),
        ('EXCUSED', 'Excused'),
    ]
    SESSION_CHOICES = [
        ('MORNING_DRILL', 'Morning Drill'),
        ('FITNESS', 'Fitness & Gym'),
        ('TACTICAL', 'Tactical Practice'),
        ('MATCH_SIM', 'Match Simulation'),
    ]
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attendance_records')
    coach = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='recorded_attendances')
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PRESENT')
    session_type = models.CharField(max_length=30, choices=SESSION_CHOICES, default='MORNING_DRILL')
    remarks = models.CharField(max_length=255, blank=True, default='')

    # Round Figure Attendance & Multi-viewpoint metrics
    matches_scheduled = models.PositiveIntegerField(default=5)
    matches_played = models.PositiveIntegerField(default=3)
    drills_attended = models.PositiveIntegerField(default=4)
    practice_matches = models.PositiveIntegerField(default=2)
    selection_status = models.CharField(max_length=20, default='SELECTED')

    def __str__(self):
        return f"{self.player.username} - {self.date} - {self.matches_played}/{self.matches_scheduled} Matches"


class FacilityBooking(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending Approval'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]
    facility_name = models.CharField(max_length=150)
    facility_type = models.CharField(max_length=50, default='Outdoor Ground')
    booked_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='facility_bookings')
    booking_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    purpose = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    remarks = models.CharField(max_length=255, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.facility_name} - {self.booking_date} ({self.status})"


class Equipment(models.Model):
    CONDITION_CHOICES = [
        ('EXCELLENT', 'Excellent'),
        ('GOOD', 'Good'),
        ('FAIR', 'Fair'),
        ('DAMAGED', 'Needs Repair'),
    ]
    name = models.CharField(max_length=150)
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE, related_name='equipment')
    total_quantity = models.PositiveIntegerField(default=10)
    available_quantity = models.PositiveIntegerField(default=10)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='GOOD')
    storage_location = models.CharField(max_length=100, default='Sports Room Rack A')

    def __str__(self):
        return f"{self.name} ({self.available_quantity}/{self.total_quantity} Available)"


class EquipmentIssue(models.Model):
    STATUS_CHOICES = [
        ('PENDING_ORG', 'Pending Organization Review'),
        ('PENDING_ADMIN', 'Pending Admin Approval'),
        ('APPROVED', 'Issued / In Use'),
        ('RETURNED', 'Returned'),
        ('REJECTED', 'Rejected'),
        ('PENDING', 'Pending (Legacy)'),
    ]
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='issue_logs')
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='equipment_requests')
    organization = models.ForeignKey('Organization', on_delete=models.SET_NULL, null=True, blank=True, related_name='equipment_issues')
    quantity = models.PositiveIntegerField(default=1)
    request_date = models.DateField(auto_now_add=True)
    expected_return = models.DateField()
    returned_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING_ORG')
    remarks = models.CharField(max_length=255, blank=True, default='')
    admin_remarks = models.CharField(max_length=255, blank=True, default='')

    def __str__(self):
        return f"{self.equipment.name} x{self.quantity} to {self.requested_by.username} ({self.status})"


class Certificate(models.Model):
    certificate_code = models.CharField(max_length=50, unique=True, default=uuid.uuid4)
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='certificates')
    tournament = models.ForeignKey(Tournament, on_delete=models.SET_NULL, null=True, blank=True, related_name='issued_certificates')
    title = models.CharField(max_length=200, default='Certificate of Merit & Participation')
    achievement = models.CharField(max_length=200, default='Champion - First Place')
    event_name = models.CharField(max_length=200, default='University Annual Sports Championship')
    issue_date = models.DateField(auto_now_add=True)
    signed_by = models.CharField(max_length=100, default='Sports Director & Chief Coach')

    def __str__(self):
        return f"{self.certificate_code} - {self.player.username}"


class Notification(models.Model):
    TYPE_CHOICES = [
        ('MATCH', 'Match Alert'),
        ('TOURNAMENT', 'Tournament Notice'),
        ('BOOKING', 'Facility Booking'),
        ('EQUIPMENT', 'Equipment Update'),
        ('GENERAL', 'Campus Sports Notice'),
    ]
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='notifications') # None = broadcast
    target_role = models.CharField(max_length=20, default='ALL') # ADMIN, ORGANIZER, COACH, PLAYER, ALL
    title = models.CharField(max_length=200)
    message = models.TextField()
    category = models.CharField(max_length=20, choices=TYPE_CHOICES, default='GENERAL')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.category}] {self.title}"


class Feedback(models.Model):
    CATEGORY_CHOICES = [
        ('GENERAL', 'General Feedback'),
        ('EQUIPMENT', 'Equipment Defect / Request'),
        ('GROUND', 'Ground & Facility Maintenance'),
        ('COACHING', 'Coaching & Training Query'),
        ('TOURNAMENT', 'Tournament / Match Grievance'),
    ]
    STATUS_CHOICES = [
        ('PENDING', 'Pending Review'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
    ]
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='feedbacks')
    name = models.CharField(max_length=120)
    email = models.EmailField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='GENERAL')
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    admin_reply = models.TextField(blank=True, default='')
    target_role = models.CharField(max_length=20, default='ADMIN') # ADMIN, ORGANIZER, COACH
    sender_role = models.CharField(max_length=20, default='PLAYER') # PLAYER, COACH, ORGANIZER
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.status}] {self.subject} by {self.name} -> {self.target_role}"


class Organization(models.Model):
    name = models.CharField(max_length=150, unique=True)
    coordinator_name = models.CharField(max_length=120, default='Sports Secretary')
    coordinator = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_organizations')
    email = models.EmailField(blank=True, default='')
    phone = models.CharField(max_length=20, blank=True, default='')
    city = models.CharField(max_length=100, default='Ahmedabad')
    sport = models.ForeignKey(Sport, on_delete=models.SET_NULL, null=True, blank=True)
    selected_coach = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='hired_by_organizations')
    active_tournaments_count = models.PositiveIntegerField(default=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class CoachHistory(models.Model):
    coach = models.OneToOneField(User, on_delete=models.CASCADE, related_name='coach_history')
    teams_led_count = models.PositiveIntegerField(default=5)
    winners_count = models.PositiveIntegerField(default=4)
    win_percentage = models.DecimalField(max_digits=5, decimal_places=1, default=80.0)
    experience_years = models.PositiveIntegerField(default=7)
    specialization = models.CharField(max_length=150, default='Cricket & Athletics Tactical Training')
    reviews_data = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"History of {self.coach.get_full_name() or self.coach.username}"


class PlayerTestReport(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='test_reports')
    coach = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='conducted_tests')
    fitness_index = models.PositiveIntegerField(default=92)
    sprint_100m_sec = models.DecimalField(max_digits=4, decimal_places=2, default=11.5)
    yoyo_stamina_level = models.DecimalField(max_digits=4, decimal_places=1, default=18.2)
    agility_score = models.PositiveIntegerField(default=88)
    technical_rating = models.PositiveIntegerField(default=90)
    coach_remarks = models.TextField(default='High match readiness, excellent agility and stamina.')
    test_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Report: {self.player.username} on {self.test_date}"

