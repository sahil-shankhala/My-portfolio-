import os
import django
import datetime
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sports_backend.settings')
django.setup()

from django.contrib.auth.models import User
from api.models import (
    UserProfile, RoleChoices, Sport, Team, PlayerDetail,
    Tournament, Match, Attendance, FacilityBooking,
    Equipment, EquipmentIssue, Certificate, Notification, Feedback
)

def seed():
    print("[*] Starting database seeding with multi-sport matches...")

    # Reliable Image URLs
    AVATARS = {
        'admin': 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=200&q=80',
        'coach': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=200&q=80',
        'sahil': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=200&q=80',
        'rohit': 'https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?auto=format&fit=crop&w=200&q=80',
        'priya': 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=200&q=80',
        'amit': 'https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=200&q=80',
    }

    LOGOS = {
        'cricket1': 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80',
        'cricket2': 'https://images.unsplash.com/photo-1531415074868-036b107e775a?auto=format&fit=crop&w=200&q=80',
        'football1': 'https://images.unsplash.com/photo-1508098682722-e99c43a406b2?auto=format&fit=crop&w=200&q=80',
        'football2': 'https://images.unsplash.com/photo-1518091043644-c1d4457512c6?auto=format&fit=crop&w=200&q=80',
        'badminton1': 'https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?auto=format&fit=crop&w=200&q=80',
        'badminton2': 'https://images.unsplash.com/photo-1613918431703-aa6321c18bf7?auto=format&fit=crop&w=200&q=80',
        'basketball1': 'https://images.unsplash.com/photo-1546519638-68e109498ffc?auto=format&fit=crop&w=200&q=80',
        'basketball2': 'https://images.unsplash.com/photo-1519766304817-4f37bda74a29?auto=format&fit=crop&w=200&q=80',
    }

    # Create Users
    users_data = [
        {
            'username': 'admin',
            'email': 'admin@sportscomplex.edu',
            'password': 'admin123',
            'first_name': 'Prof. Rajesh',
            'last_name': 'Mehta',
            'role': RoleChoices.ADMIN,
            'phone': '+91 98765 43210',
            'bio': 'Chief Sports Director & Administrative Head of University Sports Complex.',
            'avatar': AVATARS['admin'],
            'is_superuser': True,
            'is_staff': True,
        },
        {
            'username': 'coach_rahul',
            'email': 'rahul.coach@sportscomplex.edu',
            'password': 'coach123',
            'first_name': 'Rahul',
            'last_name': 'Prajapati',
            'role': RoleChoices.COACH,
            'phone': '+91 98234 56789',
            'bio': 'Senior Cricket & Athletic Coach with BCCI Level 2 Certification.',
            'avatar': AVATARS['coach'],
            'is_superuser': False,
            'is_staff': False,
        },
        {
            'username': 'player_sahil',
            'email': 'sahil.player@sportscomplex.edu',
            'password': 'player123',
            'first_name': 'Sahil',
            'last_name': 'Shankhala',
            'role': RoleChoices.PLAYER,
            'phone': '+91 98111 22334',
            'bio': 'All-Rounder Cricket Captain & Collegiate Football Center-Forward.',
            'avatar': AVATARS['sahil'],
            'is_superuser': False,
            'is_staff': False,
        },
        {
            'username': 'organizer_amit',
            'email': 'amit.events@sportscomplex.edu',
            'password': 'organizer123',
            'first_name': 'Amit',
            'last_name': 'Sharma',
            'role': RoleChoices.ORGANIZER,
            'phone': '+91 98999 88776',
            'bio': 'Head Coordinator for Inter-College Sports Meets & Tournaments.',
            'avatar': AVATARS['amit'],
            'is_superuser': False,
            'is_staff': False,
        },
        {
            'username': 'player_rohit',
            'email': 'rohit@sportscomplex.edu',
            'password': 'player123',
            'first_name': 'Rohit',
            'last_name': 'Verma',
            'role': RoleChoices.PLAYER,
            'phone': '+91 98777 66554',
            'bio': 'Pace Bowler & Basketball Point Guard.',
            'avatar': AVATARS['rohit'],
            'is_superuser': False,
            'is_staff': False,
        },
        {
            'username': 'player_priya',
            'email': 'priya@sportscomplex.edu',
            'password': 'player123',
            'first_name': 'Priya',
            'last_name': 'Patel',
            'role': RoleChoices.PLAYER,
            'phone': '+91 98666 55443',
            'bio': 'Badminton State Gold Medalist and Singles Champion.',
            'avatar': AVATARS['priya'],
            'is_superuser': False,
            'is_staff': False,
        },
    ]

    users = {}
    for ud in users_data:
        u, created = User.objects.get_or_create(username=ud['username'], defaults={'email': ud['email']})
        u.set_password(ud['password'])
        u.first_name = ud['first_name']
        u.last_name = ud['last_name']
        u.is_superuser = ud.get('is_superuser', False)
        u.is_staff = ud.get('is_staff', False)
        u.save()

        profile, _ = UserProfile.objects.get_or_create(user=u)
        profile.role = ud['role']
        profile.phone = ud['phone']
        profile.bio = ud['bio']
        profile.avatar_url = ud['avatar']
        profile.save()

        users[ud['username']] = u

    # Create Sports
    sports_data = [
        {'name': 'Cricket', 'category': 'Outdoor', 'icon': 'cricket', 'description': 'T20 and One Day Championship matches on the Main Oval.'},
        {'name': 'Football', 'category': 'Outdoor', 'icon': 'soccer', 'description': '11-a-side football on synthetic turf with floodlights.'},
        {'name': 'Badminton', 'category': 'Indoor', 'icon': 'badminton', 'description': 'Four wooden-floored courts with Yonex synthetic mats.'},
        {'name': 'Basketball', 'category': 'Indoor/Outdoor', 'icon': 'basketball', 'description': 'Standard FIBA hardcourt with spring hoops.'},
        {'name': 'Volleyball', 'category': 'Outdoor', 'icon': 'volleyball', 'description': 'Standard outdoor sand and hard courts.'},
    ]

    sports = {}
    for sd in sports_data:
        s, _ = Sport.objects.get_or_create(name=sd['name'], defaults=sd)
        sports[sd['name']] = s

    # Create Teams
    teams_data = [
        {
            'name': 'Titan Strikers',
            'sport': sports['Cricket'],
            'coach': users['coach_rahul'],
            'captain': users['player_sahil'],
            'logo_url': LOGOS['cricket1'],
            'wins': 14,
            'losses': 3,
            'draws': 1,
        },
        {
            'name': 'Phoenix Warriors',
            'sport': sports['Cricket'],
            'coach': users['coach_rahul'],
            'captain': users['player_rohit'],
            'logo_url': LOGOS['cricket2'],
            'wins': 11,
            'losses': 5,
            'draws': 0,
        },
        {
            'name': 'Royal Falcons FC',
            'sport': sports['Football'],
            'coach': users['coach_rahul'],
            'captain': users['player_sahil'],
            'logo_url': LOGOS['football1'],
            'wins': 9,
            'losses': 2,
            'draws': 2,
        },
        {
            'name': 'Spartan Gunners FC',
            'sport': sports['Football'],
            'coach': users['coach_rahul'],
            'captain': users['player_rohit'],
            'logo_url': LOGOS['football2'],
            'wins': 8,
            'losses': 3,
            'draws': 1,
        },
        {
            'name': 'Yonex Smashers (Badminton)',
            'sport': sports['Badminton'],
            'coach': users['coach_rahul'],
            'captain': users['player_priya'],
            'logo_url': LOGOS['badminton1'],
            'wins': 15,
            'losses': 1,
            'draws': 0,
        },
        {
            'name': 'Shuttle Masters (Badminton)',
            'sport': sports['Badminton'],
            'coach': users['coach_rahul'],
            'captain': users['player_sahil'],
            'logo_url': LOGOS['badminton2'],
            'wins': 12,
            'losses': 4,
            'draws': 0,
        },
        {
            'name': 'Apex Blazers',
            'sport': sports['Basketball'],
            'coach': users['coach_rahul'],
            'captain': users['player_rohit'],
            'logo_url': LOGOS['basketball1'],
            'wins': 8,
            'losses': 4,
            'draws': 0,
        },
        {
            'name': 'Viper Dunkers',
            'sport': sports['Basketball'],
            'coach': users['coach_rahul'],
            'captain': users['player_sahil'],
            'logo_url': LOGOS['basketball2'],
            'wins': 7,
            'losses': 5,
            'draws': 0,
        },
    ]

    teams = {}
    for td in teams_data:
        t, _ = Team.objects.get_or_create(name=td['name'], defaults=td)
        for k, v in td.items():
            setattr(t, k, v)
        t.save()
        teams[td['name']] = t

    # Create Player Details
    player_details_data = [
        {
            'user': users['player_sahil'],
            'team': teams['Titan Strikers'],
            'sport': sports['Cricket'],
            'position': 'All-Rounder & Captain',
            'jersey_number': 7,
            'matches_played': 28,
            'runs_or_goals': 842,
            'wickets_or_assists': 34,
            'win_rate': 82.5,
            'mvp_awards': 6,
            'fitness_score': 94,
            'blood_group': 'B+',
            'height_cm': 180,
            'weight_kg': 72.5,
            'achievements': 'Player of the Tournament 2025, Inter-College Cricket Champion, Fastest 50 in Campus League',
        },
        {
            'user': users['player_rohit'],
            'team': teams['Phoenix Warriors'],
            'sport': sports['Cricket'],
            'position': 'Opening Fast Bowler',
            'jersey_number': 18,
            'matches_played': 24,
            'runs_or_goals': 210,
            'wickets_or_assists': 42,
            'win_rate': 71.0,
            'mvp_awards': 4,
            'fitness_score': 89,
            'blood_group': 'O+',
            'height_cm': 183,
            'weight_kg': 76.0,
            'achievements': 'Best Bowler Award (5-wicket haul vs State Univ), Silver in High Jump',
        },
        {
            'user': users['player_priya'],
            'team': teams['Yonex Smashers (Badminton)'],
            'sport': sports['Badminton'],
            'position': 'Singles & Mixed Doubles Specialist',
            'jersey_number': 1,
            'matches_played': 32,
            'runs_or_goals': 148,
            'wickets_or_assists': 28,
            'win_rate': 90.0,
            'mvp_awards': 8,
            'fitness_score': 96,
            'blood_group': 'A+',
            'height_cm': 168,
            'weight_kg': 58.0,
            'achievements': 'State Championship Gold Medalist 2025, GTU Badminton MVP 2024',
        },
    ]

    for pdd in player_details_data:
        pd, _ = PlayerDetail.objects.get_or_create(user=pdd['user'], defaults=pdd)
        for k, v in pdd.items():
            setattr(pd, k, v)
        pd.save()

    # Create Tournaments
    today = datetime.date.today()
    tournaments_data = [
        {
            'title': 'GTU Inter-College Cricket Trophy 2026',
            'sport': sports['Cricket'],
            'organizer': users['organizer_amit'],
            'start_date': today - datetime.timedelta(days=5),
            'end_date': today + datetime.timedelta(days=7),
            'venue': 'Main Stadium & Oval Grounds',
            'prize_pool': '₹1,00,000 + Championship Cup',
            'status': 'ONGOING',
            'description': 'Premier collegiate championship featuring top university teams across the state.',
            'banner_url': LOGOS['cricket1'],
        },
        {
            'title': 'All India University Football Cup',
            'sport': sports['Football'],
            'organizer': users['organizer_amit'],
            'start_date': today - datetime.timedelta(days=1),
            'end_date': today + datetime.timedelta(days=10),
            'venue': 'Synthetic Football Turf A',
            'prize_pool': '₹75,000 + Medals',
            'status': 'ONGOING',
            'description': '32-team knockout cup for collegiate football stars.',
            'banner_url': LOGOS['football1'],
        },
        {
            'title': 'Inter-Department Badminton Open',
            'sport': sports['Badminton'],
            'organizer': users['organizer_amit'],
            'start_date': today - datetime.timedelta(days=2),
            'end_date': today + datetime.timedelta(days=4),
            'venue': 'Indoor Sports Complex Hall 1',
            'prize_pool': '₹30,000 + Trophies',
            'status': 'ONGOING',
            'description': 'Men and Women singles tournament with 64 players participating.',
            'banner_url': LOGOS['badminton1'],
        },
        {
            'title': 'Collegiate Basketball Super League',
            'sport': sports['Basketball'],
            'organizer': users['organizer_amit'],
            'start_date': today - datetime.timedelta(days=3),
            'end_date': today + datetime.timedelta(days=5),
            'venue': 'Basketball FIBA Arena Court 1',
            'prize_pool': '₹40,000 + Shield',
            'status': 'ONGOING',
            'description': 'Inter-college championship with FIBA official rules and 3-point shootout.',
            'banner_url': LOGOS['basketball1'],
        },
    ]

    tournaments = {}
    for td in tournaments_data:
        t, _ = Tournament.objects.get_or_create(title=td['title'], defaults=td)
        for k, v in td.items():
            setattr(t, k, v)
        t.save()
        tournaments[td['title']] = t

    # MULTIPLE GAMES: CRICKET, FOOTBALL, BADMINTON, BASKETBALL
    matches_data = [
        # 1. Cricket Live Match
        {
            'tournament': tournaments['GTU Inter-College Cricket Trophy 2026'],
            'sport': sports['Cricket'],
            'team_a': teams['Titan Strikers'],
            'team_b': teams['Phoenix Warriors'],
            'match_date': timezone.now() - datetime.timedelta(hours=1),
            'venue': 'Main Cricket Oval - Pitch 1',
            'status': 'LIVE',
            'score_team_a': '178/4 (18.2 ov)',
            'score_team_b': '165/7 (20.0 ov)',
            'current_detail': 'Titan Strikers need 12 runs in 10 balls | Sahil 64*(38)',
            'winner': None,
            'commentary': [
                {'time': '18.2 ov', 'text': 'FOUR! Sahil executes a glorious cover drive to the boundary!', 'tag': 'BOUNDARY'},
                {'time': '18.1 ov', 'text': '1 run, pushed into the gap at mid-wicket for a quick single.', 'tag': 'RUN'},
                {'time': '17.6 ov', 'text': 'SIX! Massive pull shot over deep square leg! 92 meters!', 'tag': 'SIX'},
                {'time': '17.3 ov', 'text': 'WICKET! Rohit strikes with a yorker! Off stump uprooted!', 'tag': 'WICKET'},
                {'time': '16.4 ov', 'text': '2 runs, excellent running between the wickets.', 'tag': 'RUN'},
            ],
        },
        # 2. Football Live Match
        {
            'tournament': tournaments['All India University Football Cup'],
            'sport': sports['Football'],
            'team_a': teams['Royal Falcons FC'],
            'team_b': teams['Spartan Gunners FC'],
            'match_date': timezone.now() - datetime.timedelta(minutes=45),
            'venue': 'Synthetic Football Turf A',
            'status': 'LIVE',
            'score_team_a': '2',
            'score_team_b': '1',
            'current_detail': '2nd Half - 76th Minute | Falcons leading by 1 goal',
            'winner': None,
            'commentary': [
                {'time': '74\'', 'text': 'GOAL! Sahil slots the ball into bottom right corner!', 'tag': 'GOAL'},
                {'time': '61\'', 'text': 'Yellow card given for late tackle on the counter-attack.', 'tag': 'FOUL'},
                {'time': '34\'', 'text': 'GOAL! Spartan Gunners equalize from a powerful header!', 'tag': 'GOAL'},
                {'time': '12\'', 'text': 'GOAL! Opening breakthrough by Royal Falcons striker.', 'tag': 'GOAL'},
            ],
        },
        # 3. Badminton Live Match
        {
            'tournament': tournaments['Inter-Department Badminton Open'],
            'sport': sports['Badminton'],
            'team_a': teams['Yonex Smashers (Badminton)'],
            'team_b': teams['Shuttle Masters (Badminton)'],
            'match_date': timezone.now() - datetime.timedelta(minutes=30),
            'venue': 'Indoor Wooden Court 1',
            'status': 'LIVE',
            'score_team_a': '20 (Set 3)',
            'score_team_b': '19 (Set 3)',
            'current_detail': 'MATCH POINT! Set 1: 21-18, Set 2: 19-21, Set 3: 20-19 | Priya serving',
            'winner': None,
            'commentary': [
                {'time': 'Set 3 (20-19)', 'text': 'POINT! Priya hits an unreturnable cross-court smash!', 'tag': 'SMASH'},
                {'time': 'Set 3 (19-19)', 'text': 'Deuce avoided, fierce drop shot close to the net.', 'tag': 'POINT'},
                {'time': 'Set 2', 'text': 'Set 2 won by Shuttle Masters 21-19 after a 32-shot rally.', 'tag': 'SET_WIN'},
                {'time': 'Set 1', 'text': 'Set 1 won by Yonex Smashers 21-18.', 'tag': 'SET_WIN'},
            ],
        },
        # 4. Basketball Live Match
        {
            'tournament': tournaments['Collegiate Basketball Super League'],
            'sport': sports['Basketball'],
            'team_a': teams['Apex Blazers'],
            'team_b': teams['Viper Dunkers'],
            'match_date': timezone.now() - datetime.timedelta(minutes=20),
            'venue': 'Basketball FIBA Arena',
            'status': 'LIVE',
            'score_team_a': '86',
            'score_team_b': '82',
            'current_detail': '4th Quarter - 2:15 remaining | Apex Blazers ahead by 4',
            'winner': None,
            'commentary': [
                {'time': 'Q4 2:15', 'text': 'THREE-POINTER! Swish from beyond the arc by Rohit!', 'tag': 'THREE_PTR'},
                {'time': 'Q4 3:40', 'text': 'Slam Dunk! Fast break transition executed cleanly.', 'tag': 'DUNK'},
                {'time': 'Q4 5:00', 'text': 'Free throw converted successfully (+1 pt).', 'tag': 'FREE_THROW'},
            ],
        },
        # 5. Scheduled Cricket Match
        {
            'tournament': tournaments['GTU Inter-College Cricket Trophy 2026'],
            'sport': sports['Cricket'],
            'team_a': teams['Phoenix Warriors'],
            'team_b': teams['Titan Strikers'],
            'match_date': timezone.now() + datetime.timedelta(days=2, hours=4),
            'venue': 'Main Cricket Oval - Pitch 1',
            'status': 'SCHEDULED',
            'score_team_a': '0/0',
            'score_team_b': '0/0',
            'current_detail': 'Trophy Final scheduled for Sunday 10:00 AM',
            'winner': None,
            'commentary': [],
        },
    ]

    for md in matches_data:
        m, _ = Match.objects.get_or_create(
            team_a=md['team_a'],
            team_b=md['team_b'],
            venue=md['venue'],
            match_date=md['match_date'],
            defaults=md
        )
        for k, v in md.items():
            setattr(m, k, v)
        m.save()

    # Seed Feedbacks / Enquiries
    feedbacks_data = [
        {
            'name': 'Rahul Prajapati',
            'email': 'rahul@sportscomplex.edu',
            'category': 'EQUIPMENT',
            'subject': 'Request for additional SG Cricket Balls for net practice',
            'message': 'During morning net practice sessions, the number of turf balls is insufficient for 14 squad players.',
            'status': 'RESOLVED',
            'admin_reply': 'Approved. 2 new boxes of SG League balls added to Equipment Room Rack A.',
        },
        {
            'name': 'Sahil Shankhala',
            'email': 'sahil@sportscomplex.edu',
            'category': 'GROUND',
            'subject': 'Football Ground floodlight angle adjustment',
            'message': 'East floodlight tower #3 has a slight shadow over penalty box during evening practice matches.',
            'status': 'IN_PROGRESS',
            'admin_reply': 'Campus maintenance team has scheduled inspection on Tuesday 4 PM.',
        },
        {
            'name': 'Priya Patel',
            'email': 'priya@sportscomplex.edu',
            'category': 'COACHING',
            'subject': 'Inquiry regarding weekend badminton training camp',
            'message': 'Are non-squad college students allowed to register for the upcoming weekend shuttle drills?',
            'status': 'RESOLVED',
            'admin_reply': 'Yes, open registration starts Friday via the sports portal.',
        },
    ]
    for fb in feedbacks_data:
        Feedback.objects.get_or_create(
            subject=fb['subject'],
            defaults=fb
        )

    print("[OK] Multi-sport seed data and feedbacks updated successfully!")

    # Run role-based enhancements (Organizations, Coach History, Test Reports)
    try:
        import seed_enhancements
        seed_enhancements.run()
    except Exception as e:
        print(f"[*] Note on seed enhancements: {e}")

if __name__ == '__main__':
    seed()
