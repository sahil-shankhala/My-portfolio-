import datetime
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    UserProfile, RoleChoices, Sport, Team, PlayerDetail,
    Tournament, Match, Attendance, FacilityBooking,
    Equipment, EquipmentIssue, Certificate, Notification, Feedback,
    Organization, CoachHistory, PlayerTestReport
)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['role', 'phone', 'avatar_url', 'bio', 'date_of_birth', 'emergency_contact']


class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)
    full_name = serializers.SerializerMethodField()
    role = serializers.SerializerMethodField()
    avatar_url = serializers.SerializerMethodField()
    phone = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'full_name', 'role', 'avatar_url', 'phone', 'profile']

    def get_full_name(self, obj):
        name = f"{obj.first_name} {obj.last_name}".strip()
        return name if name else obj.username

    def get_role(self, obj):
        if obj.is_superuser:
            return RoleChoices.ADMIN
        profile = getattr(obj, 'profile', None)
        if not profile:
            return RoleChoices.PLAYER
        role = profile.role
        if role in ('ORGANIZATION', 'ORGANIZER'):
            return RoleChoices.ORGANIZER
        return role

    def get_avatar_url(self, obj):
        profile = getattr(obj, 'profile', None)
        return profile.avatar_url if profile else ''

    def get_phone(self, obj):
        profile = getattr(obj, 'profile', None)
        return profile.phone if profile else ''


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    role = serializers.CharField(required=False, default=RoleChoices.PLAYER)
    phone = serializers.CharField(required=False, allow_blank=True, default='')
    specialization = serializers.CharField(required=False, allow_blank=True, default='')
    organization_name = serializers.CharField(required=False, allow_blank=True, default='')
    sport = serializers.IntegerField(required=False, allow_null=True)
    team_name = serializers.CharField(required=False, allow_blank=True, default='')

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'role', 'phone', 'specialization', 'organization_name', 'sport', 'team_name']

    def create(self, validated_data):
        raw_role = validated_data.pop('role', RoleChoices.PLAYER).strip().upper()
        if raw_role in ('ORGANIZATION', 'ORGANIZER'):
            role = RoleChoices.ORGANIZER
        elif raw_role == RoleChoices.COACH:
            role = RoleChoices.COACH
        else:
            role = RoleChoices.PLAYER

        phone = validated_data.pop('phone', '')
        specialization = validated_data.pop('specialization', '')
        org_name = validated_data.pop('organization_name', '')
        sport_id = validated_data.pop('sport', None)
        team_name = validated_data.pop('team_name', '')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()

        UserProfile.objects.create(user=user, role=role, phone=phone)

        if role == RoleChoices.PLAYER:
            PlayerDetail.objects.create(user=user)
        elif role == RoleChoices.COACH:
            spec = specialization or 'General Sports Strategy & Tactical Conditioning'
            CoachHistory.objects.create(
                coach=user,
                specialization=spec,
                experience_years=3,
                win_percentage=75.0,
                teams_led_count=2,
                winners_count=1,
                reviews_data=[{
                    'author': 'University Sports Directorate',
                    'rating': 5,
                    'comment': f'Certified coach specializing in {spec}. Verified credentials.',
                    'date': '2026-11-01'
                }]
            )
        elif role == RoleChoices.ORGANIZER:
            from .models import Organization, Sport, Team
            clean_org_name = org_name.strip() or f"{user.get_full_name() or user.username}'s Sports Guild"
            if Organization.objects.filter(name=clean_org_name).exists():
                clean_org_name = f"{clean_org_name} ({user.username})"

            sport_obj = None
            if sport_id:
                try:
                    sport_obj = Sport.objects.get(id=sport_id)
                except Sport.DoesNotExist:
                    pass

            org = Organization.objects.create(
                name=clean_org_name,
                coordinator=user,
                coordinator_name=user.get_full_name() or user.username,
                email=user.email,
                phone=phone,
                sport=sport_obj
            )

            if team_name.strip() and sport_obj:
                Team.objects.create(
                    name=team_name.strip(),
                    sport=sport_obj,
                    organization=org,
                )

        return user


class SportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sport
        fields = '__all__'


class TeamSerializer(serializers.ModelSerializer):
    sport_name = serializers.ReadOnlyField(source='sport.name')
    organization_name = serializers.ReadOnlyField(source='organization.name')
    coach_name = serializers.ReadOnlyField(source='coach.get_full_name')
    captain_name = serializers.ReadOnlyField(source='captain.get_full_name')
    players_count = serializers.SerializerMethodField()

    class Meta:
        model = Team
        fields = '__all__'

    def get_players_count(self, obj):
        return obj.players.count()


class PlayerDetailSerializer(serializers.ModelSerializer):
    user_info = UserSerializer(source='user', read_only=True)
    sport_name = serializers.ReadOnlyField(source='sport.name')
    team_name = serializers.ReadOnlyField(source='team.name')

    class Meta:
        model = PlayerDetail
        fields = '__all__'


class TournamentSerializer(serializers.ModelSerializer):
    sport_name = serializers.ReadOnlyField(source='sport.name')
    organizer_name = serializers.ReadOnlyField(source='organizer.get_full_name')
    teams_details = TeamSerializer(source='teams', many=True, read_only=True)

    class Meta:
        model = Tournament
        fields = '__all__'


class MatchSerializer(serializers.ModelSerializer):
    sport_name = serializers.ReadOnlyField(source='sport.name')
    tournament_title = serializers.ReadOnlyField(source='tournament.title')
    team_a_name = serializers.ReadOnlyField(source='team_a.name')
    team_b_name = serializers.ReadOnlyField(source='team_b.name')
    team_a_logo = serializers.ReadOnlyField(source='team_a.logo_url')
    team_b_logo = serializers.ReadOnlyField(source='team_b.logo_url')
    winner_name = serializers.ReadOnlyField(source='winner.name')

    class Meta:
        model = Match
        fields = '__all__'


class AttendanceSerializer(serializers.ModelSerializer):
    player_name = serializers.ReadOnlyField(source='player.get_full_name')
    player_username = serializers.ReadOnlyField(source='player.username')
    coach_name = serializers.ReadOnlyField(source='coach.get_full_name')
    sport_name = serializers.SerializerMethodField()
    team_name = serializers.SerializerMethodField()

    class Meta:
        model = Attendance
        fields = '__all__'
        read_only_fields = ['coach']

    def validate(self, attrs):
        m_played = attrs.get('matches_played')
        m_sched = attrs.get('matches_scheduled')
        if m_played is not None and m_sched is not None:
            if m_played > m_sched:
                raise serializers.ValidationError({'matches_played': f'Matches played ({m_played}) cannot exceed scheduled matches ({m_sched}).'})
        if m_played is not None and m_played < 0:
            raise serializers.ValidationError({'matches_played': 'Matches played cannot be negative.'})
        if m_sched is not None and m_sched < 1:
            raise serializers.ValidationError({'matches_scheduled': 'Scheduled matches must be at least 1.'})
        if attrs.get('drills_attended', 0) < 0:
            raise serializers.ValidationError({'drills_attended': 'Drills attended cannot be negative.'})
        if attrs.get('practice_matches', 0) < 0:
            raise serializers.ValidationError({'practice_matches': 'Practice matches cannot be negative.'})
        return attrs

    def get_sport_name(self, obj):
        p = getattr(obj.player, 'player_detail', None)
        if p and p.sport:
            return p.sport.name
        return ''

    def get_team_name(self, obj):
        p = getattr(obj.player, 'player_detail', None)
        if p and p.team:
            return p.team.name
        return ''


class FacilityBookingSerializer(serializers.ModelSerializer):
    booked_by_name = serializers.ReadOnlyField(source='booked_by.get_full_name')

    class Meta:
        model = FacilityBooking
        fields = '__all__'
        read_only_fields = ['booked_by']


class EquipmentSerializer(serializers.ModelSerializer):
    sport_name = serializers.ReadOnlyField(source='sport.name')

    class Meta:
        model = Equipment
        fields = '__all__'

    def validate(self, attrs):
        total = attrs.get('total_quantity', getattr(self.instance, 'total_quantity', 10))
        avail = attrs.get('available_quantity', getattr(self.instance, 'available_quantity', total))

        if total < 1:
            raise serializers.ValidationError({'total_quantity': 'Total quantity must be at least 1.'})
        if avail < 0:
            raise serializers.ValidationError({'available_quantity': 'Available stock cannot be negative.'})
        if avail > total:
            raise serializers.ValidationError({'available_quantity': f'Available quantity ({avail}) cannot exceed total quantity ({total}).'})
        return attrs


class EquipmentIssueSerializer(serializers.ModelSerializer):
    equipment_name = serializers.ReadOnlyField(source='equipment.name')
    sport_name = serializers.ReadOnlyField(source='equipment.sport.name')
    requested_by_name = serializers.ReadOnlyField(source='requested_by.get_full_name')
    organization_name = serializers.ReadOnlyField(source='organization.name')

    class Meta:
        model = EquipmentIssue
        fields = '__all__'
        read_only_fields = ['requested_by', 'returned_date', 'organization']

    def validate_quantity(self, value):
        if value < 1:
            raise serializers.ValidationError('Requested quantity must be at least 1.')
        return value

    def validate(self, attrs):
        expected = attrs.get('expected_return')
        if expected and expected < datetime.date.today():
            raise serializers.ValidationError({'expected_return': 'Expected return date cannot be in the past.'})
        return attrs


class CertificateSerializer(serializers.ModelSerializer):
    player_name = serializers.ReadOnlyField(source='player.get_full_name')
    tournament_name = serializers.ReadOnlyField(source='tournament.title')

    class Meta:
        model = Certificate
        fields = '__all__'


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'


class FeedbackSerializer(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source='user.get_full_name')

    class Meta:
        model = Feedback
        fields = '__all__'
        read_only_fields = ['user', 'sender_role']


class OrganizationSerializer(serializers.ModelSerializer):
    sport_name = serializers.ReadOnlyField(source='sport.name')
    coordinator_name_display = serializers.ReadOnlyField(source='coordinator.get_full_name')
    coordinator_username = serializers.ReadOnlyField(source='coordinator.username')
    selected_coach_name = serializers.ReadOnlyField(source='selected_coach.get_full_name')

    class Meta:
        model = Organization
        fields = '__all__'


class CoachHistorySerializer(serializers.ModelSerializer):
    coach_name = serializers.ReadOnlyField(source='coach.get_full_name')
    coach_username = serializers.ReadOnlyField(source='coach.username')
    coach_email = serializers.ReadOnlyField(source='coach.email')
    coach_phone = serializers.ReadOnlyField(source='coach.profile.phone')
    avatar_url = serializers.ReadOnlyField(source='coach.profile.avatar_url')
    assigned_teams = serializers.SerializerMethodField()

    class Meta:
        model = CoachHistory
        fields = '__all__'

    def get_assigned_teams(self, obj):
        return [
            {
                'id': t.id,
                'name': t.name,
                'sport_name': t.sport.name if t.sport else ''
            }
            for t in obj.coach.coached_teams.all()
        ]


class PlayerTestReportSerializer(serializers.ModelSerializer):
    player_name = serializers.ReadOnlyField(source='player.get_full_name')
    coach_name = serializers.ReadOnlyField(source='coach.get_full_name')

    class Meta:
        model = PlayerTestReport
        fields = '__all__'
        read_only_fields = ['coach']



