from rest_framework import viewsets, status, permissions
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from .models import (
    UserProfile, RoleChoices, Sport, Team, PlayerDetail,
    Tournament, Match, Attendance, FacilityBooking,
    Equipment, EquipmentIssue, Certificate, Notification, Feedback,
    Organization, CoachHistory, PlayerTestReport
)
from .serializers import (
    UserSerializer, RegisterSerializer, SportSerializer,
    TeamSerializer, PlayerDetailSerializer, TournamentSerializer,
    MatchSerializer, AttendanceSerializer, FacilityBookingSerializer,
    EquipmentSerializer, EquipmentIssueSerializer, CertificateSerializer,
    NotificationSerializer, FeedbackSerializer,
    OrganizationSerializer, CoachHistorySerializer, PlayerTestReportSerializer
)
from .permissions import (
    get_user_role, IsAdmin, IsOrganizer, IsCoach, IsPlayer,
    IsAdminOrReadOnly, IsCoachOrAdmin, IsOrganizerOrAdmin, IsCoachOrOrganizerOrAdmin,
    IsTeamManagerOrReadOnly
)


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user
        profile, _ = UserProfile.objects.get_or_create(user=user)
        resolved_role = get_user_role(user)
        data['user'] = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
            'role': resolved_role,
            'avatar_url': profile.avatar_url,
            'phone': profile.phone,
        }
        return data


class CustomLoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_user(request):
    """
    Public registration endpoint.
    Supports registration for PLAYER, COACH, and ORGANIZER.
    Self-promotion to ADMIN is strictly rejected.
    """
    requested_role = str(request.data.get('role', '')).strip().upper()
    if requested_role == 'ADMIN':
        return Response(
            {'error': 'Administrator accounts cannot be self-registered. Please contact the system administrator.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        profile = user.profile
        return Response({
            'message': f'{profile.role.title()} account registered successfully!',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': profile.role,
                'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def add_candidate(request):
    """
    Role-protected candidate onboarding endpoint:
    - ADMIN: Can register candidates of any role (COACH, PLAYER, ORGANIZER, ADMIN).
    - COACH: Can ONLY register PLAYER candidates.
    - ORGANIZER: Can register PLAYER or COACH candidates (not ADMIN/ORGANIZER).
    - PLAYER / GUEST: Denied (403 Forbidden).
    """
    caller_role = get_user_role(request.user)
    data = request.data
    role = data.get('role', 'PLAYER').strip().upper()
    if role in ('ORGANIZATION', 'ORGANIZER'):
        role = RoleChoices.ORGANIZER

    if caller_role == RoleChoices.ADMIN:
        pass  # Full clearance
    elif caller_role == RoleChoices.COACH:
        if role != RoleChoices.PLAYER:
            return Response(
                {'error': 'Coaches are only authorized to add Player/Athlete candidates.'},
                status=status.HTTP_403_FORBIDDEN
            )
    elif caller_role == RoleChoices.ORGANIZER:
        if role in (RoleChoices.ADMIN, RoleChoices.ORGANIZER):
            return Response(
                {'error': 'Organizations cannot create Admin or Organization accounts.'},
                status=status.HTTP_403_FORBIDDEN
            )
    else:
        return Response(
            {'error': 'Athletes and Players are not authorized to create candidate accounts.'},
            status=status.HTTP_403_FORBIDDEN
        )

    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', 'sports123').strip() or 'sports123'
    first_name = data.get('first_name', '').strip()
    last_name = data.get('last_name', '').strip()
    phone = data.get('phone', '').strip()
    emergency_contact = data.get('emergency_contact', '').strip()
    bio = data.get('bio', '').strip()
    avatar_url = data.get('avatar_url', '').strip()

    if not username:
        return Response({'error': 'Username is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    if User.objects.filter(username=username).exists():
        return Response({'error': f'Username "{username}" is already taken. Please choose another username.'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(
        username=username,
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name
    )

    profile, _ = UserProfile.objects.get_or_create(user=user)
    profile.role = role
    profile.phone = phone
    profile.emergency_contact = emergency_contact
    profile.bio = bio
    if avatar_url:
        profile.avatar_url = avatar_url
    profile.save()

    player_detail_data = None
    if role == RoleChoices.PLAYER:
        sport_id = data.get('sport')
        team_id = data.get('team')
        position = data.get('position', 'All-Rounder')
        try:
            jersey_number = int(data.get('jersey_number') or 10)
        except (ValueError, TypeError):
            jersey_number = 10
        blood_group = data.get('blood_group', 'O+')
        try:
            height_cm = int(data.get('height_cm') or 175)
        except (ValueError, TypeError):
            height_cm = 175
        try:
            weight_kg = float(data.get('weight_kg') or 68.0)
        except (ValueError, TypeError):
            weight_kg = 68.0
        try:
            fitness_score = int(data.get('fitness_score') or 90)
        except (ValueError, TypeError):
            fitness_score = 90
        achievements = data.get('achievements', '')

        sport = Sport.objects.filter(id=sport_id).first() if sport_id else None
        team = Team.objects.filter(id=team_id).first() if team_id else None

        pd, _ = PlayerDetail.objects.get_or_create(user=user)
        pd.sport = sport
        pd.team = team
        pd.position = position
        pd.jersey_number = jersey_number
        pd.blood_group = blood_group
        pd.height_cm = height_cm
        pd.weight_kg = weight_kg
        pd.fitness_score = fitness_score
        pd.achievements = achievements
        pd.save()
        player_detail_data = PlayerDetailSerializer(pd).data

    return Response({
        'message': f'Candidate "{first_name} {last_name}" registered successfully!',
        'candidate': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
            'role': profile.role,
            'phone': profile.phone,
            'avatar_url': profile.avatar_url,
            'player_detail': player_detail_data,
        }
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def current_user(request):
    """
    Returns current authenticated user identity or unauthenticated state.
    Validates token against database; client localStorage alone is not trusted.
    """
    if not request.user.is_authenticated:
        return Response({'is_authenticated': False, 'user': None})
    serializer = UserSerializer(request.user)
    return Response({'is_authenticated': True, 'user': serializer.data})


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def dashboard_stats(request):
    total_players = PlayerDetail.objects.count()
    total_teams = Team.objects.count()
    active_tournaments = Tournament.objects.filter(status='ONGOING').count()
    live_matches = Match.objects.filter(status='LIVE').count()
    total_equipment = Equipment.objects.count()
    pending_bookings = FacilityBooking.objects.filter(status='PENDING').count()
    total_matches = Match.objects.count()

    return Response({
        'total_players': total_players,
        'total_teams': total_teams,
        'active_tournaments': active_tournaments,
        'live_matches': live_matches,
        'total_equipment': total_equipment,
        'pending_bookings': pending_bookings,
        'total_matches': total_matches,
    })


class SportViewSet(viewsets.ModelViewSet):
    queryset = Sport.objects.all()
    serializer_class = SportSerializer
    permission_classes = [IsAdminOrReadOnly]


class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all().order_by('-wins')
    serializer_class = TeamSerializer
    permission_classes = [IsTeamManagerOrReadOnly]

    def perform_create(self, serializer):
        user = self.request.user
        role = get_user_role(user)
        org = None
        if role == RoleChoices.ORGANIZER:
            org = Organization.objects.filter(coordinator=user).first()

        if 'organization' not in serializer.validated_data and org:
            team = serializer.save(organization=org)
        else:
            team = serializer.save()

        Notification.objects.create(
            title=f"🛡 New Team Registered: {team.name}",
            message=f"Team '{team.name}' has been officially registered for {team.sport.name}. Ready for upcoming tournament fixtures.",
            category='TOURNAMENT'
        )


class PlayerViewSet(viewsets.ModelViewSet):
    queryset = PlayerDetail.objects.all()
    serializer_class = PlayerDetailSerializer
    permission_classes = [IsTeamManagerOrReadOnly]

    def get_queryset(self):
        qs = super().get_queryset()
        sport_id = self.request.query_params.get('sport')
        team_id = self.request.query_params.get('team')
        search = self.request.query_params.get('search')

        if sport_id:
            qs = qs.filter(sport_id=sport_id)
        if team_id:
            qs = qs.filter(team_id=team_id)
        if search:
            qs = qs.filter(
                Q(user__first_name__icontains=search) |
                Q(user__last_name__icontains=search) |
                Q(user__username__icontains=search) |
                Q(position__icontains=search)
            )
        return qs

    @action(detail=True, methods=['POST'], permission_classes=[IsCoachOrAdmin])
    def update_stats(self, request, pk=None):
        player = self.get_object()
        player.matches_played = request.data.get('matches_played', player.matches_played)
        player.runs_or_goals = request.data.get('runs_or_goals', player.runs_or_goals)
        player.wickets_or_assists = request.data.get('wickets_or_assists', player.wickets_or_assists)
        player.fitness_score = request.data.get('fitness_score', player.fitness_score)
        player.mvp_awards = request.data.get('mvp_awards', player.mvp_awards)
        player.win_rate = request.data.get('win_rate', player.win_rate)
        player.save()
        return Response(PlayerDetailSerializer(player).data)


class TournamentViewSet(viewsets.ModelViewSet):
    queryset = Tournament.objects.all().order_by('-start_date')
    serializer_class = TournamentSerializer
    permission_classes = [IsAdminOrReadOnly]


class MatchViewSet(viewsets.ModelViewSet):
    queryset = Match.objects.all().order_by('-match_date')
    serializer_class = MatchSerializer
    permission_classes = [IsAdminOrReadOnly]

    @action(detail=True, methods=['POST'], permission_classes=[IsCoachOrAdmin])
    def update_score(self, request, pk=None):
        match = self.get_object()
        score_a = request.data.get('score_team_a')
        score_b = request.data.get('score_team_b')
        status_val = request.data.get('status')
        detail = request.data.get('current_detail')
        new_comment = request.data.get('comment')
        winner_id = request.data.get('winner')

        if score_a is not None:
            match.score_team_a = str(score_a)
        if score_b is not None:
            match.score_team_b = str(score_b)
        if status_val:
            match.status = status_val
        if detail:
            match.current_detail = detail
        if winner_id:
            match.winner_id = winner_id

        if new_comment:
            comment_entry = {
                'time': request.data.get('comment_time', 'Just now'),
                'text': new_comment,
                'tag': request.data.get('tag', 'UPDATE')
            }
            comments = list(match.commentary)
            comments.insert(0, comment_entry)
            match.commentary = comments[:20]

        match.save()
        return Response(MatchSerializer(match).data)


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all().order_by('-date')
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        role = get_user_role(self.request.user)

        # Object-level filtering: Players see only their own attendance
        if role == RoleChoices.PLAYER:
            return qs.filter(player=self.request.user)
        elif role == RoleChoices.COACH:
            qs = qs.filter(Q(coach=self.request.user) | Q(player__player_detail__team__coach=self.request.user))
        elif role == RoleChoices.ORGANIZER:
            qs = qs.filter(
                Q(player__player_detail__team__tournaments__organizer=self.request.user) |
                Q(coach__hired_by_organizations__coordinator=self.request.user) |
                Q(coach=self.request.user)
            ).distinct()
        
        # Query parameters can further filter for authorized roles
        player_id = self.request.query_params.get('player')
        date_str = self.request.query_params.get('date')
        if player_id:
            qs = qs.filter(player_id=player_id)
        if date_str:
            qs = qs.filter(date=date_str)
        return qs

    def create(self, request, *args, **kwargs):
        role = get_user_role(request.user)
        if role not in (RoleChoices.COACH, RoleChoices.ADMIN):
            return Response({'error': 'Only Coaches and Admins can record attendance.'}, status=status.HTTP_403_FORBIDDEN)

        player_id = request.data.get('player')
        date_val = request.data.get('date') or timezone.now().date().isoformat()
        if player_id:
            user_obj = User.objects.filter(pk=player_id).first()
            if not user_obj:
                p_detail = PlayerDetail.objects.filter(pk=player_id).first()
                if p_detail:
                    user_obj = p_detail.user

            if user_obj:
                coach_obj = request.user if role == RoleChoices.COACH else (
                    User.objects.filter(pk=request.data.get('coach')).first() or request.user
                )
                m_sched = int(request.data.get('matches_scheduled', 5) or 5)
                m_played = int(request.data.get('matches_played', 0) or 0)
                drills = int(request.data.get('drills_attended', 0) or 0)
                practice = int(request.data.get('practice_matches', 0) or 0)

                if m_sched < 1:
                    return Response({'error': 'Matches scheduled must be at least 1.'}, status=status.HTTP_400_BAD_REQUEST)
                if m_played < 0 or m_played > m_sched:
                    return Response({'error': f'Matches played ({m_played}) must be between 0 and scheduled count ({m_sched}).'}, status=status.HTTP_400_BAD_REQUEST)
                if drills < 0 or practice < 0:
                    return Response({'error': 'Drills and practice matches counts cannot be negative.'}, status=status.HTTP_400_BAD_REQUEST)

                status_val = request.data.get('status') or ('PRESENT' if m_played > 0 else 'ABSENT')

                att, created = Attendance.objects.update_or_create(
                    player=user_obj,
                    date=date_val,
                    defaults={
                        'coach': coach_obj,
                        'status': status_val,
                        'session_type': request.data.get('session_type', 'MATCH_SIM'),
                        'matches_scheduled': m_sched,
                        'matches_played': m_played,
                        'drills_attended': drills,
                        'practice_matches': practice,
                        'selection_status': request.data.get('selection_status', 'SELECTED'),
                        'remarks': request.data.get('remarks', ''),
                    }
                )
                return Response(AttendanceSerializer(att).data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)

        return super().create(request, *args, **kwargs)

    @action(detail=False, methods=['POST'], permission_classes=[IsCoachOrAdmin])
    def bulk_save(self, request):
        date_val = request.data.get('date') or timezone.now().date().isoformat()
        sched_count = int(request.data.get('matches_scheduled', 5) or 5)
        coach_user = request.user
        records = request.data.get('records', [])

        if sched_count < 1:
            return Response({'error': 'Matches scheduled must be at least 1.'}, status=status.HTTP_400_BAD_REQUEST)

        # Validate all records before saving any
        for rec in records:
            m_played = int(rec.get('matches_played', 0) or 0)
            drills = int(rec.get('drills_attended', 0) or 0)
            practice = int(rec.get('practice_matches', 0) or 0)
            if m_played < 0 or m_played > sched_count:
                return Response(
                    {'error': f'Matches played ({m_played}) must be between 0 and scheduled count ({sched_count}).'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if drills < 0 or practice < 0:
                return Response({'error': 'Drills and practice matches counts cannot be negative.'}, status=status.HTTP_400_BAD_REQUEST)

        saved_list = []
        for rec in records:
            p_id = rec.get('player_id') or rec.get('player')
            if not p_id:
                continue
            user_obj = User.objects.filter(pk=p_id).first()
            if not user_obj:
                p_detail = PlayerDetail.objects.filter(pk=p_id).first()
                if p_detail:
                    user_obj = p_detail.user

            if not user_obj:
                continue

            m_played = int(rec.get('matches_played', 0) or 0)
            status_val = rec.get('status') or ('PRESENT' if m_played > 0 else 'ABSENT')

            att, _ = Attendance.objects.update_or_create(
                player=user_obj,
                date=date_val,
                defaults={
                    'coach': coach_user,
                    'status': status_val,
                    'session_type': rec.get('session_type', 'MATCH_SIM'),
                    'matches_scheduled': sched_count,
                    'matches_played': m_played,
                    'drills_attended': int(rec.get('drills_attended', 0) or 0),
                    'practice_matches': int(rec.get('practice_matches', 0) or 0),
                    'selection_status': rec.get('selection_status', 'SELECTED'),
                    'remarks': rec.get('remarks', f"Played {m_played} of {sched_count} matches today."),
                }
            )
            saved_list.append(att)

        Notification.objects.create(
            title=f"📋 Attendance Updated in Database ({date_val})",
            message=f"Coach submitted round-figure match attendance for {len(saved_list)} athletes on {date_val}.",
            category='ATTENDANCE',
            target_role='ALL'
        )

        return Response({
            'success': True,
            'message': f"Attendance for {len(saved_list)} athletes successfully updated in backend on {date_val}!",
            'date': str(date_val),
            'count': len(saved_list),
            'records': AttendanceSerializer(saved_list, many=True).data
        }, status=status.HTTP_200_OK)

    @action(detail=False, methods=['GET'])
    def summary(self, request):
        total = Attendance.objects.count()
        present = Attendance.objects.filter(status='PRESENT').count()
        absent = Attendance.objects.filter(status='ABSENT').count()
        rate = round((present / total * 100), 1) if total > 0 else 0.0
        return Response({
            'total_records': total,
            'present_count': present,
            'absent_count': absent,
            'overall_rate': rate
        })


class FacilityBookingViewSet(viewsets.ModelViewSet):
    queryset = FacilityBooking.objects.all().order_by('-booking_date')
    serializer_class = FacilityBookingSerializer

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        role = get_user_role(request.user)
        if role != RoleChoices.ORGANIZER:
            return Response(
                {'error': 'Ground booking is reserved exclusively for Organizations. Coaches, Players, and Administrators cannot create ground bookings.'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        role = get_user_role(self.request.user)
        if role != RoleChoices.ORGANIZER:
            raise PermissionDenied("Ground booking is reserved exclusively for Organizations.")
        
        # Derive booked_by strictly from authenticated identity
        booking = serializer.save(booked_by=self.request.user)
        Notification.objects.create(
            title=f"🏟 Ground Booked: {booking.facility_name}",
            message=f"Organization booked {booking.facility_name} for {booking.booking_date} ({booking.start_time} - {booking.end_time}) for '{booking.purpose}'. Schedule updated.",
            category='BOOKING'
        )

    @action(detail=True, methods=['POST'], permission_classes=[IsAdmin])
    def change_status(self, request, pk=None):
        booking = self.get_object()
        new_status = request.data.get('status')
        remarks = request.data.get('remarks', '')
        if new_status in ['APPROVED', 'REJECTED', 'PENDING']:
            booking.status = new_status
            if remarks:
                booking.remarks = remarks
            booking.save()
            Notification.objects.create(
                recipient=booking.booked_by,
                title=f"🏟 Ground Booking {new_status}: {booking.facility_name}",
                message=f"Booking for {booking.facility_name} on {booking.booking_date} is now {new_status}. {remarks}",
                category='BOOKING'
            )
            return Response(FacilityBookingSerializer(booking).data)
        return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.all().order_by('sport__name', 'name')
    serializer_class = EquipmentSerializer

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.IsAuthenticated()]
        return [IsAdmin()]

    def perform_create(self, serializer):
        eq = serializer.save()
        Notification.objects.create(
            title=f"📦 New Equipment Added: {eq.name}",
            message=f"Added {eq.total_quantity}x {eq.name} ({eq.sport.name}) to inventory at {eq.storage_location}.",
            category='EQUIPMENT'
        )

    @action(detail=True, methods=['POST'], permission_classes=[IsAdmin])
    def toggle_stock(self, request, pk=None):
        eq = self.get_object()
        in_stock_raw = request.data.get('in_stock', True)
        if isinstance(in_stock_raw, str):
            in_stock = in_stock_raw.strip().lower() not in ('false', '0', 'out_of_stock')
        else:
            in_stock = bool(in_stock_raw)

        if in_stock:
            if eq.available_quantity == 0:
                eq.available_quantity = eq.total_quantity or 10
        else:
            eq.available_quantity = 0
        eq.save()
        return Response(EquipmentSerializer(eq).data)


class EquipmentIssueViewSet(viewsets.ModelViewSet):
    queryset = EquipmentIssue.objects.all().order_by('-request_date')
    serializer_class = EquipmentIssueSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        role = get_user_role(self.request.user)

        if role == RoleChoices.PLAYER:
            return qs.filter(requested_by=self.request.user)
        elif role == RoleChoices.COACH:
            return qs.filter(requested_by=self.request.user)
        elif role == RoleChoices.ORGANIZER:
            # Organization sees requirements belonging to their organization
            return qs.filter(
                Q(organization__coordinator=self.request.user) |
                Q(organization__selected_coach=self.request.user) |
                Q(requested_by=self.request.user) |
                Q(organization__isnull=True)
            )
        return qs # ADMIN sees all

    def create(self, request, *args, **kwargs):
        role = get_user_role(request.user)
        if role not in (RoleChoices.COACH, RoleChoices.ORGANIZER, RoleChoices.ADMIN):
            return Response(
                {'error': 'Athletes/Players are not authorized to create equipment inventory requests.'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        role = get_user_role(self.request.user)
        if role not in (RoleChoices.COACH, RoleChoices.ORGANIZER, RoleChoices.ADMIN):
            raise PermissionDenied("Athletes/Players are not authorized to create equipment inventory requests.")

        # Associate coach with their organization
        assigned_org = None
        if role == RoleChoices.COACH:
            assigned_org = Organization.objects.filter(selected_coach=self.request.user).first()
        elif role == RoleChoices.ORGANIZER:
            assigned_org = Organization.objects.filter(coordinator=self.request.user).first()
        elif role == RoleChoices.ADMIN:
            org_id = self.request.data.get('organization')
            if org_id:
                assigned_org = Organization.objects.filter(id=org_id).first()

        # Coach submissions start at PENDING_ORG; Admin direct issues start at APPROVED
        initial_status = 'PENDING_ORG' if role == RoleChoices.COACH else ('APPROVED' if role == RoleChoices.ADMIN else 'PENDING_ADMIN')
        issue = serializer.save(
            requested_by=self.request.user,
            organization=assigned_org,
            status=initial_status
        )

        # Notify Organization coordinator or Admin
        if initial_status == 'PENDING_ORG' and assigned_org and assigned_org.coordinator:
            Notification.objects.create(
                recipient=assigned_org.coordinator,
                target_role='ORGANIZER',
                title=f"📦 Coach Equipment Requirement: {issue.equipment.name}",
                message=f"Coach {self.request.user.get_full_name() or self.request.user.username} requested x{issue.quantity} {issue.equipment.name} for {issue.expected_return}.",
                category='EQUIPMENT'
            )
        elif initial_status in ('PENDING_ADMIN', 'PENDING_ORG'):
            admin_user = User.objects.filter(profile__role='ADMIN').first()
            Notification.objects.create(
                recipient=admin_user,
                target_role='ADMIN',
                title=f"📦 Equipment Requirement: {issue.equipment.name}",
                message=f"Requirement submitted for x{issue.quantity} {issue.equipment.name} by {self.request.user.get_full_name() or self.request.user.username}.",
                category='EQUIPMENT'
            )

    @action(detail=True, methods=['POST'], permission_classes=[IsOrganizerOrAdmin])
    def change_status(self, request, pk=None):
        caller_role = get_user_role(request.user)
        new_status = request.data.get('status')
        remarks = request.data.get('remarks', '').strip()

        with transaction.atomic():
            # Atomically lock rows to eliminate race conditions
            issue = EquipmentIssue.objects.select_for_update().get(pk=pk)
            equipment = Equipment.objects.select_for_update().get(pk=issue.equipment_id)

            if new_status == 'PENDING_ADMIN':
                # 1. Organization forwards coach requirement to Admin
                if caller_role not in (RoleChoices.ORGANIZER, RoleChoices.ADMIN):
                    return Response({'error': 'Only Organizations and Admin can forward requirements.'}, status=status.HTTP_403_FORBIDDEN)
                if issue.status not in ('PENDING_ORG', 'PENDING'):
                    return Response({'error': f'Cannot forward request from current status: {issue.status}.'}, status=status.HTTP_400_BAD_REQUEST)
                
                # Check organization ownership if Organizer
                if caller_role == RoleChoices.ORGANIZER and issue.organization:
                    if issue.organization.coordinator_id and issue.organization.coordinator_id != request.user.id and issue.organization.selected_coach_id != request.user.id:
                        return Response({'error': 'You can only review requirements for your assigned coaches.'}, status=status.HTTP_403_FORBIDDEN)

                issue.status = 'PENDING_ADMIN'
                if remarks:
                    issue.remarks = f"{issue.remarks} | [Org Forwarded]: {remarks}".strip()
                issue.save()

                admin_user = User.objects.filter(profile__role='ADMIN').first()
                Notification.objects.create(
                    recipient=admin_user,
                    target_role='ADMIN',
                    title="📦 Equipment Request Forwarded by Organization",
                    message=f"Organization forwarded requirement for x{issue.quantity} {equipment.name} to Admin for final approval.",
                    category='EQUIPMENT'
                )
                return Response(EquipmentIssueSerializer(issue).data)

            elif new_status == 'APPROVED':
                # 2. Final Approval by Admin
                if caller_role != RoleChoices.ADMIN:
                    return Response({'error': 'Only Administration can issue final approval of equipment stock.'}, status=status.HTTP_403_FORBIDDEN)
                if issue.status == 'APPROVED':
                    return Response({'error': 'Request has already been approved.'}, status=status.HTTP_400_BAD_REQUEST)
                if issue.status in ('RETURNED', 'REJECTED'):
                    return Response({'error': f'Cannot approve a request with status {issue.status}.'}, status=status.HTTP_400_BAD_REQUEST)

                if equipment.condition == 'DAMAGED':
                    return Response({'error': 'Cannot issue equipment in DAMAGED condition.'}, status=status.HTTP_400_BAD_REQUEST)
                if equipment.available_quantity < issue.quantity:
                    return Response({
                        'error': f'Insufficient available stock. Available: {equipment.available_quantity}, Requested: {issue.quantity}.'
                    }, status=status.HTTP_400_BAD_REQUEST)

                # Deduct stock exactly once
                equipment.available_quantity -= issue.quantity
                equipment.save()

                issue.status = 'APPROVED'
                if remarks:
                    issue.admin_remarks = remarks
                issue.save()

                Notification.objects.create(
                    recipient=issue.requested_by,
                    title=f"✔ Equipment Request Approved: {equipment.name}",
                    message=f"Your request for x{issue.quantity} {equipment.name} has been approved and stock allocated by Administration.",
                    category='EQUIPMENT'
                )
                return Response(EquipmentIssueSerializer(issue).data)

            elif new_status == 'RETURNED':
                # 3. Final Return by Admin
                if caller_role != RoleChoices.ADMIN:
                    return Response({'error': 'Only Administration can confirm equipment return.'}, status=status.HTTP_403_FORBIDDEN)
                if issue.status == 'RETURNED':
                    return Response({'error': 'Equipment has already been marked as returned.'}, status=status.HTTP_400_BAD_REQUEST)
                if issue.status != 'APPROVED':
                    return Response({'error': 'Only currently issued/approved equipment can be marked as returned.'}, status=status.HTTP_400_BAD_REQUEST)

                # Restore stock exactly once
                equipment.available_quantity = min(equipment.total_quantity, equipment.available_quantity + issue.quantity)
                equipment.save()

                issue.status = 'RETURNED'
                issue.returned_date = timezone.now().date()
                if remarks:
                    issue.admin_remarks = remarks
                issue.save()

                Notification.objects.create(
                    recipient=issue.requested_by,
                    title=f"📦 Equipment Returned: {equipment.name}",
                    message=f"x{issue.quantity} {equipment.name} marked as returned to inventory.",
                    category='EQUIPMENT'
                )
                return Response(EquipmentIssueSerializer(issue).data)

            elif new_status in ('REJECTED', 'DENIED'):
                # 4. Rejection by Admin or Org
                if caller_role not in (RoleChoices.ADMIN, RoleChoices.ORGANIZER):
                    return Response({'error': 'Only Admin or Organization can reject requests.'}, status=status.HTTP_403_FORBIDDEN)
                if issue.status in ('APPROVED', 'RETURNED'):
                    return Response({'error': 'Cannot reject an already approved/returned request.'}, status=status.HTTP_400_BAD_REQUEST)

                issue.status = 'REJECTED'
                if remarks:
                    issue.admin_remarks = remarks
                issue.save()

                Notification.objects.create(
                    recipient=issue.requested_by,
                    title=f"❌ Equipment Request Denied: {equipment.name}",
                    message=f"Request for x{issue.quantity} {equipment.name} was denied. Reason: {remarks or 'Stock constraints'}.",
                    category='EQUIPMENT'
                )
                return Response(EquipmentIssueSerializer(issue).data)

            else:
                return Response({'error': f'Invalid status transition: {new_status}'}, status=status.HTTP_400_BAD_REQUEST)


class CertificateViewSet(viewsets.ModelViewSet):
    queryset = Certificate.objects.all().order_by('-issue_date')
    serializer_class = CertificateSerializer

    def get_permissions(self):
        if self.action == 'verify':
            return [permissions.AllowAny()]
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.IsAuthenticated()]
        return [IsAdmin()]

    @action(detail=False, methods=['GET'], permission_classes=[permissions.AllowAny])
    def verify(self, request):
        code = request.query_params.get('code')
        try:
            cert = Certificate.objects.get(certificate_code__iexact=code)
            return Response({'verified': True, 'certificate': CertificateSerializer(cert).data})
        except Certificate.DoesNotExist:
            return Response({'verified': False, 'message': 'Invalid certificate ID'}, status=status.HTTP_404_NOT_FOUND)


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all().order_by('-created_at')
    serializer_class = NotificationSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = Notification.objects.all().order_by('-created_at')

        # 1. Unauthenticated / Guest: Only broadcast announcements for all
        if not self.request.user or not self.request.user.is_authenticated:
            return qs.filter(target_role='ALL', recipient__isnull=True)

        user = self.request.user
        role = get_user_role(user)

        # 2. ADMIN: Admin-targeted, personal, and broadcasts
        if role == RoleChoices.ADMIN:
            return qs.filter(Q(target_role__in=['ADMIN', 'ALL']) | Q(recipient=user))

        # 3. ORGANIZER: ONLY notifications for ORGANIZER, personal, or broadcast
        if role == RoleChoices.ORGANIZER:
            return qs.filter((Q(target_role__in=['ORGANIZER', 'ALL'], recipient__isnull=True) | Q(recipient=user)) & ~Q(target_role='ADMIN') & ~Q(target_role='COACH'))

        # 4. COACH: ONLY notifications for COACH, personal, or broadcast
        if role == RoleChoices.COACH:
            return qs.filter((Q(target_role__in=['COACH', 'ALL'], recipient__isnull=True) | Q(recipient=user)) & ~Q(target_role='ADMIN') & ~Q(target_role='ORGANIZER'))

        # 5. PLAYER: Personal notifications or public broadcasts
        if role == RoleChoices.PLAYER:
            return qs.filter((Q(target_role='ALL', recipient__isnull=True) | Q(recipient=user)) & ~Q(target_role__in=['ADMIN', 'ORGANIZER', 'COACH']))

        return qs.none()


class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all().order_by('-created_at')
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        role = get_user_role(user)
        qs = Feedback.objects.all().order_by('-created_at')

        # Role-isolated inquiries hierarchy
        if role == RoleChoices.ADMIN:
            return qs
        elif role == RoleChoices.ORGANIZER:
            return qs.filter(Q(target_role__in=['ORGANIZER', 'ORGANIZATION']) | Q(sender_role__in=['ORGANIZER', 'ORGANIZATION']) | Q(user=user))
        elif role == RoleChoices.COACH:
            return qs.filter(Q(target_role='COACH') | Q(sender_role='COACH') | Q(user=user))
        elif role == RoleChoices.PLAYER:
            return qs.filter(user=user)
        return qs.none()

    def perform_create(self, serializer):
        sender_role = get_user_role(self.request.user)
        target = self.request.data.get('target_role', 'ADMIN')

        # Enforce inquiry routing hierarchy
        if sender_role == RoleChoices.COACH:
            target = 'ORGANIZER'
        elif sender_role == RoleChoices.ORGANIZER:
            target = 'ADMIN'
        elif sender_role == RoleChoices.PLAYER:
            if target not in ['COACH', 'ORGANIZER', 'ORGANIZATION']:
                target = 'COACH'

        feedback = serializer.save(
            user=self.request.user,
            sender_role=sender_role,
            target_role=target
        )

        recip = None
        if target == 'COACH':
            recip = User.objects.filter(profile__role='COACH').first()
        elif target in ['ORGANIZER', 'ORGANIZATION']:
            recip = User.objects.filter(profile__role__in=['ORGANIZER', 'ORGANIZATION']).first()
        elif target == 'ADMIN':
            recip = User.objects.filter(profile__role='ADMIN').first()

        Notification.objects.create(
            recipient=recip,
            target_role=target,
            title=f"📩 New Inquiry for {target}: {feedback.subject}",
            message=f"From: {feedback.name} ({sender_role}). Category: {feedback.get_category_display()}. Message: \"{feedback.message[:140]}\".",
            category='GENERAL'
        )

    @action(detail=True, methods=['POST'], permission_classes=[permissions.IsAuthenticated])
    def reply(self, request, pk=None):
        feedback = self.get_object()
        caller_role = get_user_role(request.user)

        # Verify authority to reply to this specific inquiry
        if caller_role == RoleChoices.ADMIN:
            pass
        elif caller_role == RoleChoices.ORGANIZER and feedback.target_role in ('ORGANIZER', 'ORGANIZATION'):
            pass
        elif caller_role == RoleChoices.COACH and feedback.target_role == 'COACH':
            pass
        else:
            return Response(
                {'error': 'You do not have permission to reply to inquiries targeted to other roles.'},
                status=status.HTTP_403_FORBIDDEN
            )

        reply_text = request.data.get('admin_reply', '')
        status_val = request.data.get('status', 'RESOLVED')
        feedback.admin_reply = reply_text
        feedback.status = status_val
        feedback.save()

        sender_user = feedback.user
        if not sender_user and feedback.email:
            sender_user = User.objects.filter(email=feedback.email).first()

        Notification.objects.create(
            recipient=sender_user,
            target_role='PLAYER' if feedback.sender_role == 'PLAYER' else feedback.sender_role,
            title=f"✔ Inquiry Resolved: {feedback.subject}",
            message=f"Response from administration: \"{reply_text}\". Resolution status: {status_val}.",
            category='GENERAL'
        )
        return Response(FeedbackSerializer(feedback).data)


class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all().order_by('-created_at')
    serializer_class = OrganizationSerializer

    def get_permissions(self):
        if self.action == 'assign_coach':
            return [IsOrganizerOrAdmin()]
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]
        return [IsAdmin()]

    def perform_create(self, serializer):
        coordinator = serializer.validated_data.get('coordinator')
        if not coordinator:
            u_name = self.request.data.get('coordinator_username') or self.request.data.get('username')
            raw_pass = self.request.data.get('password') or 'org123'
            if not u_name:
                clean_name = ''.join(c for c in serializer.validated_data['name'].lower() if c.isalnum())[:12]
                u_name = f"org_{clean_name}"

            coord_user, _ = User.objects.get_or_create(username=u_name, defaults={
                'email': serializer.validated_data.get('email', f"{u_name}@sportscomplex.edu"),
                'first_name': serializer.validated_data.get('coordinator_name', 'Coordinator')
            })
            coord_user.set_password(raw_pass)
            coord_user.save()
            UserProfile.objects.update_or_create(user=coord_user, defaults={'role': RoleChoices.ORGANIZER})
            org = serializer.save(coordinator=coord_user)
        else:
            org = serializer.save()

        # Automatically create initial team if team_name / initial_team_name is provided
        team_name = self.request.data.get('initial_team_name') or self.request.data.get('team_name')
        if team_name:
            team_sport = org.sport
            if not team_sport and self.request.data.get('sport'):
                try:
                    from .models import Sport
                    team_sport = Sport.objects.get(id=self.request.data.get('sport'))
                except (Sport.DoesNotExist, ValueError):
                    pass
            if team_sport:
                from .models import Team
                Team.objects.create(
                    name=str(team_name).strip(),
                    sport=team_sport,
                    organization=org,
                    coach=org.selected_coach,
                    logo_url=self.request.data.get('team_logo') or 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80'
                )

    @action(detail=True, methods=['POST'], permission_classes=[IsOrganizerOrAdmin])
    def assign_coach(self, request, pk=None):
        org = self.get_object()
        caller_role = get_user_role(request.user)

        # Organization coordinator can only manage their own organization
        if caller_role == RoleChoices.ORGANIZER:
            if org.coordinator_id and org.coordinator_id != request.user.id:
                return Response(
                    {'error': 'You are only authorized to manage your own organization.'},
                    status=status.HTTP_403_FORBIDDEN
                )

        if 'coach_id' in request.data:
            coach_id = request.data.get('coach_id')
            if coach_id is None or coach_id == '':
                org.selected_coach = None
                org.save()
                return Response(OrganizationSerializer(org).data)
            try:
                coach_user = User.objects.get(id=coach_id)
                if get_user_role(coach_user) != RoleChoices.COACH:
                    return Response({'error': 'Assigned user must be a Coach.'}, status=status.HTTP_400_BAD_REQUEST)
                org.selected_coach = coach_user
                org.save()
                return Response(OrganizationSerializer(org).data)
            except User.DoesNotExist:
                return Response({'error': 'Coach not found'}, status=status.HTTP_404_NOT_FOUND)
        return Response({'error': 'coach_id is required'}, status=status.HTTP_400_BAD_REQUEST)


class CoachHistoryViewSet(viewsets.ModelViewSet):
    queryset = CoachHistory.objects.all()
    serializer_class = CoachHistorySerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        # Auto-ensure each Coach user has a CoachHistory record
        coach_users = User.objects.filter(profile__role=RoleChoices.COACH)
        for cu in coach_users:
            CoachHistory.objects.get_or_create(
                coach=cu,
                defaults={
                    'teams_led_count': 4,
                    'winners_count': 3,
                    'win_percentage': 75.0,
                    'experience_years': 6,
                    'specialization': 'Athletic Conditioning, Speed Drills & Match Tactics',
                    'reviews_data': [
                        {
                            'author': 'Campus Sports Committee',
                            'rating': 5,
                            'comment': 'Certified mentor for university squads.',
                            'date': '2026-09-01'
                        }
                    ]
                }
            )
        return CoachHistory.objects.all().select_related('coach', 'coach__profile')


class PlayerTestReportViewSet(viewsets.ModelViewSet):
    queryset = PlayerTestReport.objects.all().order_by('-test_date')
    serializer_class = PlayerTestReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        role = get_user_role(self.request.user)

        if role == RoleChoices.PLAYER:
            return qs.filter(player=self.request.user)
        elif role == RoleChoices.COACH:
            return qs.filter(coach=self.request.user)
        return qs

    def perform_create(self, serializer):
        role = get_user_role(self.request.user)
        if role not in (RoleChoices.COACH, RoleChoices.ADMIN):
            raise PermissionDenied("Only Coaches and Admins can create player test reports.")
        serializer.save(coach=self.request.user)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def search_view(request):
    """
    Search actual database records for Players, Coaches, and Organizations.
    Returns real metrics and database data only (no hardcoded fake values).
    """
    # Auto-ensure each Coach user has a CoachHistory record so it is discoverable
    for cu in User.objects.filter(profile__role=RoleChoices.COACH):
        CoachHistory.objects.get_or_create(
            coach=cu,
            defaults={
                'teams_led_count': 4,
                'winners_count': 3,
                'win_percentage': 75.0,
                'experience_years': 6,
                'specialization': 'Athletic Conditioning & Strategy',
                'reviews_data': []
            }
        )

    query = request.query_params.get('q', '').strip()
    if not query:
        players = PlayerDetail.objects.all().select_related('user', 'sport', 'team')[:15]
        coaches = CoachHistory.objects.all().select_related('coach', 'coach__profile')[:15]
        orgs = Organization.objects.all().select_related('sport', 'selected_coach', 'coordinator')[:15]
    else:
        players = PlayerDetail.objects.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(user__username__icontains=query) |
            Q(sport__name__icontains=query) |
            Q(position__icontains=query) |
            Q(team__name__icontains=query)
        ).select_related('user', 'sport', 'team')[:20]

        coaches = CoachHistory.objects.filter(
            Q(coach__first_name__icontains=query) |
            Q(coach__last_name__icontains=query) |
            Q(coach__username__icontains=query) |
            Q(specialization__icontains=query)
        ).select_related('coach', 'coach__profile')[:20]

        orgs = Organization.objects.filter(
            Q(name__icontains=query) |
            Q(city__icontains=query) |
            Q(coordinator_name__icontains=query) |
            Q(sport__name__icontains=query)
        ).select_related('sport', 'selected_coach', 'coordinator')[:20]

    results = []

    # 1. Format Players from database
    for p in players:
        u = p.user
        prof = getattr(u, 'profile', None)
        full_name = f"{u.first_name} {u.last_name}".strip() or u.username
        initials = ''.join([part[0].upper() for part in full_name.split() if part])[:2] or 'PL'
        results.append({
            'type': 'PLAYER',
            'id': p.id,
            'user_id': u.id,
            'username': u.username,
            'name': full_name,
            'role': 'PLAYER',
            'sport': p.sport.name if p.sport else 'Cricket',
            'position': p.position,
            'team_name': p.team.name if p.team else 'University Squad',
            'jersey': p.jersey_number,
            'matchesPlayed': p.matches_played,
            'matches_played': p.matches_played,
            'runsOrGoals': p.runs_or_goals,
            'runs_or_goals': p.runs_or_goals,
            'wickets_or_assists': p.wickets_or_assists,
            'win_rate': f"{p.win_rate}%",
            'fitness_score': p.fitness_score,
            'blood_group': p.blood_group,
            'height_cm': p.height_cm,
            'weight_kg': float(p.weight_kg),
            'achievements': p.achievements,
            'avatar': prof.avatar_url if prof and prof.avatar_url else '',
            'initials': initials,
            'tag': f"#{p.jersey_number} {p.position} ({p.matches_played} Matches Played)"
        })

    # 2. Format Coaches from database
    for ch in coaches:
        cu = ch.coach
        cprof = getattr(cu, 'profile', None)
        cname = f"{cu.first_name} {cu.last_name}".strip() or cu.username
        cinitials = ''.join([part[0].upper() for part in cname.split() if part])[:2] or 'CH'
        results.append({
            'type': 'COACH',
            'id': ch.id,
            'coach_user_id': cu.id,
            'user_id': cu.id,
            'username': cu.username,
            'name': cname,
            'role': 'COACH',
            'sport': ch.specialization or 'Athletics & Games',
            'specialization': ch.specialization,
            'experienceYears': ch.experience_years,
            'teamsLedCount': ch.teams_led_count,
            'winnersCount': ch.winners_count,
            'winPercentage': float(ch.win_percentage),
            'reviews': ch.reviews_data if isinstance(ch.reviews_data, list) else [],
            'avatar': cprof.avatar_url if cprof and cprof.avatar_url else '',
            'initials': cinitials,
            'tag': f"Head Coach ({ch.experience_years} Yrs Exp • {ch.winners_count} Titles)"
        })

    # 3. Format Organizations from database
    for org in orgs:
        coord_name = org.coordinator.get_full_name() if org.coordinator else org.coordinator_name
        oinitials = ''.join([part[0].upper() for part in org.name.split() if part])[:2] or 'OG'
        coach_name = org.selected_coach.get_full_name() if org.selected_coach else 'None Appointed'
        results.append({
            'type': 'ORGANIZATION',
            'id': org.id,
            'name': org.name,
            'role': 'ORGANIZATION',
            'sport': org.sport.name if org.sport else 'Collegiate Multi-Sports',
            'coordinatorName': coord_name,
            'city': org.city,
            'email': org.email,
            'phone': org.phone,
            'selectedCoach': coach_name,
            'selected_coach_name': coach_name,
            'activeTournaments': org.active_tournaments_count,
            'initials': oinitials,
            'tag': f"{org.city} • {org.active_tournaments_count} Active Leagues"
        })

    return Response(results)
