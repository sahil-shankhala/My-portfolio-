from django.contrib import admin
from .models import (
    UserProfile, Sport, Team, PlayerDetail, Tournament,
    Match, Attendance, FacilityBooking, Equipment,
    EquipmentIssue, Certificate, Notification, Feedback,
    Organization, CoachHistory, PlayerTestReport
)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone', 'created_at')
    list_filter = ('role',)
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'phone')

@admin.register(Sport)
class SportAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'icon')
    search_fields = ('name', 'category')

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'sport', 'coach', 'captain', 'wins', 'losses', 'draws')
    list_filter = ('sport',)
    search_fields = ('name',)

@admin.register(PlayerDetail)
class PlayerDetailAdmin(admin.ModelAdmin):
    list_display = ('user', 'team', 'sport', 'position', 'jersey_number', 'matches_played', 'fitness_score')
    list_filter = ('sport', 'team')
    search_fields = ('user__username', 'user__first_name', 'position')

@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ('title', 'sport', 'organizer', 'start_date', 'end_date', 'status', 'venue')
    list_filter = ('status', 'sport')
    search_fields = ('title', 'venue')

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('id', 'sport', 'team_a', 'team_b', 'score_team_a', 'score_team_b', 'status', 'match_date')
    list_filter = ('status', 'sport')
    search_fields = ('team_a__name', 'team_b__name', 'venue')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'get_player_name', 'player', 'date',
        'matches_scheduled', 'matches_played', 'drills_attended',
        'practice_matches', 'selection_status', 'status', 'remarks', 'coach'
    )
    list_filter = ('date', 'selection_status', 'status', 'coach')
    search_fields = ('player__username', 'player__first_name', 'player__last_name', 'remarks')
    ordering = ('-date', '-id')

    @admin.display(description='Athlete Name')
    def get_player_name(self, obj):
        return obj.player.get_full_name() or obj.player.username

@admin.register(FacilityBooking)
class FacilityBookingAdmin(admin.ModelAdmin):
    list_display = ('facility_name', 'facility_type', 'booked_by', 'booking_date', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'facility_type', 'booking_date')
    search_fields = ('facility_name', 'purpose')

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'sport', 'available_quantity', 'total_quantity', 'condition', 'storage_location')
    list_filter = ('sport', 'condition')
    search_fields = ('name',)

@admin.register(EquipmentIssue)
class EquipmentIssueAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'requested_by', 'quantity', 'request_date', 'expected_return', 'status')
    list_filter = ('status',)
    search_fields = ('equipment__name', 'requested_by__username')

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('certificate_code', 'player', 'title', 'event_name', 'achievement', 'issue_date')
    search_fields = ('certificate_code', 'player__username', 'event_name')

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'recipient', 'is_read', 'created_at')
    list_filter = ('category', 'is_read')
    search_fields = ('title', 'message')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'category', 'status', 'created_at')
    list_filter = ('status', 'category', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'coordinator_name', 'city', 'selected_coach', 'created_at')
    search_fields = ('name', 'coordinator_name', 'city')

@admin.register(CoachHistory)
class CoachHistoryAdmin(admin.ModelAdmin):
    list_display = ('coach', 'teams_led_count', 'winners_count', 'win_percentage', 'experience_years')

@admin.register(PlayerTestReport)
class PlayerTestReportAdmin(admin.ModelAdmin):
    list_display = ('player', 'coach', 'fitness_index', 'sprint_100m_sec', 'test_date')
    search_fields = ('player__username', 'coach__username')


