# -*- coding: utf-8 -*-
import os
import django
import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sports_backend.settings')
django.setup()

from django.contrib.auth.models import User
from api.models import (
    UserProfile, RoleChoices, Sport, Team, PlayerDetail,
    Tournament, Match, Attendance, FacilityBooking,
    Equipment, EquipmentIssue, Certificate, Notification, Feedback,
    Organization, CoachHistory, PlayerTestReport
)

def run():
    print("[*] Seeding role-based enhancements, organizations, coach histories, and test reports...")

    # 1. Fetch Key Users
    admin_u = User.objects.filter(username='admin').first()
    coach_u = User.objects.filter(username='coach_rahul').first()
    sahil_u = User.objects.filter(username='player_sahil').first()
    rohit_u = User.objects.filter(username='player_rohit').first()
    priya_u = User.objects.filter(username='player_priya').first()
    amit_u = User.objects.filter(username='organizer_amit').first()
    rahul_u = User.objects.filter(username='rahul').first() or sahil_u

    cricket_sport = Sport.objects.filter(name='Cricket').first()
    football_sport = Sport.objects.filter(name='Football').first()
    badminton_sport = Sport.objects.filter(name='Badminton').first()

    # 2. Seed Organizations
    org1, _ = Organization.objects.get_or_create(
        name='GTU State Athletic Federation',
        defaults={
            'coordinator_name': 'Amit Sharma (Tournament Director)',
            'coordinator': amit_u,
            'email': 'gtu.athletics@gtu.ac.in',
            'phone': '+91 98999 88776',
            'city': 'Ahmedabad',
            'sport': cricket_sport,
            'selected_coach': coach_u,
            'active_tournaments_count': 3,
        }
    )

    org2, _ = Organization.objects.get_or_create(
        name='Gujarat Inter-College Sports Council',
        defaults={
            'coordinator_name': 'Prof. Hiren Patel (Secretary)',
            'coordinator': amit_u,
            'email': 'council@gujaratsports.edu',
            'phone': '+91 97234 11223',
            'city': 'Gandhinagar',
            'sport': football_sport,
            'selected_coach': coach_u,
            'active_tournaments_count': 2,
        }
    )

    org3, _ = Organization.objects.get_or_create(
        name='Apex Collegiate Badminton Association',
        defaults={
            'coordinator_name': 'Dr. Neha Joshi (Event Convener)',
            'coordinator': amit_u,
            'email': 'badminton.apex@sportsguild.org',
            'phone': '+91 94222 33445',
            'city': 'Surat',
            'sport': badminton_sport,
            'selected_coach': coach_u,
            'active_tournaments_count': 2,
        }
    )
    print("  [+] Organizations seeded.")

    # 3. Seed Coach History
    if coach_u:
        CoachHistory.objects.update_or_create(
            coach=coach_u,
            defaults={
                'teams_led_count': 6,
                'winners_count': 5,
                'win_percentage': 83.3,
                'experience_years': 8,
                'specialization': 'Cricket Strategy, Pace Bowling Workload & Athletic Conditioning',
                'reviews_data': [
                    {
                        'author': 'Prof. Rajesh Mehta (Sports Director)',
                        'rating': 5,
                        'comment': 'Exceptional tactician. Led our University squad to 5 tournament championships in a row.',
                        'date': '2026-08-20'
                    },
                    {
                        'author': 'Sahil Shankhala (Team Captain)',
                        'rating': 5,
                        'comment': 'Coach Rahul refined my batting stance and field placement instincts. Best mentor ever.',
                        'date': '2026-09-15'
                    },
                    {
                        'author': 'Amit Sharma (Tournament Org)',
                        'rating': 5,
                        'comment': 'Teams trained by Coach Rahul demonstrate top-notch match ethics and fitness levels.',
                        'date': '2026-10-12'
                    }
                ]
            }
        )

    print("  [+] Coach Histories seeded.")

    # 4. Seed Player Test Reports
    today = datetime.date.today()
    if sahil_u:
        PlayerTestReport.objects.update_or_create(
            player=sahil_u,
            coach=coach_u,
            defaults={
                'fitness_index': 95,
                'sprint_100m_sec': 11.20,
                'yoyo_stamina_level': 19.2,
                'agility_score': 94,
                'technical_rating': 96,
                'coach_remarks': 'Elite match readiness. High composure under pressure, explosive sprint between wickets.',
                'test_date': today,
            }
        )

    if priya_u:
        PlayerTestReport.objects.update_or_create(
            player=priya_u,
            coach=coach_u,
            defaults={
                'fitness_index': 97,
                'sprint_100m_sec': 11.00,
                'yoyo_stamina_level': 19.8,
                'agility_score': 98,
                'technical_rating': 98,
                'coach_remarks': 'National-level badminton agility. Outstanding wrist flexion and drop shot recovery speed.',
                'test_date': today,
            }
        )

    if rohit_u:
        PlayerTestReport.objects.update_or_create(
            player=rohit_u,
            coach=coach_u,
            defaults={
                'fitness_index': 88,
                'sprint_100m_sec': 11.85,
                'yoyo_stamina_level': 17.5,
                'agility_score': 86,
                'technical_rating': 90,
                'coach_remarks': 'Strong run-up rhythm for fast bowling. Working on post-spell stamina recovery.',
                'test_date': today,
            }
        )

    if rahul_u:
        PlayerTestReport.objects.update_or_create(
            player=rahul_u,
            coach=coach_u,
            defaults={
                'fitness_index': 91,
                'sprint_100m_sec': 11.40,
                'yoyo_stamina_level': 18.2,
                'agility_score': 89,
                'technical_rating': 89,
                'coach_remarks': 'Solid all-round performance. Actively completed 3 out of 5 scheduled match rotations.',
                'test_date': today,
            }
        )
    print("  [+] Player Test Reports seeded.")

    # 5. Seed Multi-View Round-Figure Attendance
    sample_attendance_players = [
        (sahil_u, 5, 5, 5, 2, 'SELECTED', 'Captained and played all 5 matches today.'),
        (rahul_u, 5, 3, 4, 2, 'SELECTED', 'Scheduled 5 matches, played 3 matches actively. 4 drill sessions completed.'),
        (rohit_u, 5, 2, 3, 1, 'SELECTED', 'Played 2 fast bowling spells in matches, rested for workload control.'),
        (priya_u, 4, 4, 4, 1, 'SELECTED', 'Played all 4 scheduled badminton tournament singles sets.'),
    ]

    for p_user, sched, played, drills, practice, sel, rem in sample_attendance_players:
        if p_user:
            Attendance.objects.update_or_create(
                player=p_user,
                date=today,
                defaults={
                    'coach': coach_u,
                    'status': 'PRESENT',
                    'session_type': 'MATCH_SIM',
                    'matches_scheduled': sched,
                    'matches_played': played,
                    'drills_attended': drills,
                    'practice_matches': practice,
                    'selection_status': sel,
                    'remarks': rem,
                }
            )
    print("  [+] Round-Figure Attendance seeded.")

    # 6. Seed Inquiries Hierarchy
    sample_feedbacks = [
        # Coach -> Org
        {
            'user': coach_u,
            'name': 'Coach Rahul Prajapati',
            'email': 'rahul.coach@sportscomplex.edu',
            'category': 'EQUIPMENT',
            'subject': 'Urgent: Require 4 boxes of SG League balls for weekend finals',
            'message': 'The inter-college championship semi-finals require fresh SG leather balls and boundary ropes.',
            'target_role': 'ORGANIZER',
            'sender_role': 'COACH',
            'status': 'RESOLVED',
            'admin_reply': 'Forwarded to University Admin for stock approval. Approved and issued.',
        },
        # Player -> Coach
        {
            'user': sahil_u,
            'name': 'Sahil Shankhala (Player)',
            'email': 'sahil.player@sportscomplex.edu',
            'category': 'COACHING',
            'subject': 'Request for extra slip-catching and yorker bowling drill session',
            'message': 'Coach, can we schedule an extra 45-minute fielding drill on Thursday 6:30 AM?',
            'target_role': 'COACH',
            'sender_role': 'PLAYER',
            'status': 'RESOLVED',
            'admin_reply': 'Approved. Nets 2 and 3 reserved for slip catching drill at 6:30 AM.',
        },
        # Player -> Org
        {
            'user': priya_u,
            'name': 'Priya Patel (Player)',
            'email': 'priya.badminton@sportscomplex.edu',
            'category': 'TOURNAMENT',
            'subject': 'Confirmation regarding tournament travel accommodation',
            'message': 'Please confirm hostel shuttle departure timings for the State Badminton Open.',
            'target_role': 'ORGANIZER',
            'sender_role': 'PLAYER',
            'status': 'IN_PROGRESS',
            'admin_reply': 'Bus departs from Main Sports Complex Gate 1 at 7:30 AM on Friday.',
        },
        # Org -> Admin
        {
            'user': amit_u,
            'name': 'Amit Sharma (GTU Sports Org)',
            'email': 'amit.events@sportscomplex.edu',
            'category': 'GROUND',
            'subject': 'Permission for floodlight extension at Main Cricket Oval till 10 PM',
            'message': 'Day-night match schedule requires floodlights active till 10:00 PM on Friday and Saturday.',
            'target_role': 'ADMIN',
            'sender_role': 'ORGANIZER',
            'status': 'RESOLVED',
            'admin_reply': 'Permission granted. Electrical maintenance staff instructed for floodlight operation.',
        },
    ]

    for fb_data in sample_feedbacks:
        Feedback.objects.get_or_create(
            subject=fb_data['subject'],
            defaults=fb_data
        )
    print("  [+] Hierarchical Inquiries seeded.")

    # 7. Seed Multi-Sport Equipment with Stock Status
    all_sports_equipment = [
        # Cricket
        ('English Willow Bats (Grade 1)', 'Cricket', 12, 10, 'EXCELLENT', 'Room A - Rack 1'),
        ('SG Tournament Leather Balls (Box of 6)', 'Cricket', 25, 20, 'EXCELLENT', 'Room A - Box 3'),
        ('Batting Leg Pads & Thigh Guards', 'Cricket', 10, 8, 'GOOD', 'Room A - Rack 2'),
        ('Spring Return Target Stumps', 'Cricket', 6, 0, 'DAMAGED', 'Room A - Deprecated (Out of Stock)'),
        # Football
        ('FIFA Certified Match Footballs', 'Football', 18, 15, 'EXCELLENT', 'Room B - Ball Net 1'),
        ('Goalkeeper Padded Match Gloves', 'Football', 8, 6, 'GOOD', 'Room B - Shelf 2'),
        ('Corner Flags & Boundary Markers', 'Football', 4, 0, 'FAIR', 'Room B - Out of Stock (Missing)'),
        # Badminton
        ('Yonex Carbon-Fiber Racquets', 'Badminton', 20, 16, 'EXCELLENT', 'Indoor Court Store Rack 1'),
        ('Yonex Aerosensa Shuttlecock Barrels', 'Badminton', 40, 32, 'EXCELLENT', 'Indoor Court Store Shelf A'),
        ('Tournament Court Net Sets', 'Badminton', 4, 0, 'DAMAGED', 'Indoor Court Store - Out of Stock (Under Repair)'),
        # Basketball
        ('Spalding Official Leather Basketballs', 'Basketball', 12, 10, 'GOOD', 'Arena Equipment Closet'),
        # Tennis
        ('Wilson Championship Tennis Balls (Tins)', 'Tennis', 24, 0, 'EXCELLENT', 'Tennis Hut - Out of Stock'),
        # Athletics
        ('Electronic Digital Stopwatch Timers', 'Athletics', 10, 8, 'EXCELLENT', 'Coaches Office Safe'),
        ('High Jump Adjustable Crossbars', 'Athletics', 3, 0, 'DAMAGED', 'Athletics Shed - Out of Stock'),
    ]

    for eq_name, sp_name, tot, avail, cond, loc in all_sports_equipment:
        sp_obj = Sport.objects.filter(name=sp_name).first()
        if sp_obj:
            Equipment.objects.update_or_create(
                name=eq_name,
                defaults={
                    'sport': sp_obj,
                    'total_quantity': tot,
                    'available_quantity': avail,
                    'condition': cond,
                    'storage_location': loc,
                }
            )
    print("  [+] Multi-game Equipment inventory seeded.")

    # 8. Seed Equipment Issues at Different Workflow Stages
    cricket_bat = Equipment.objects.filter(name__icontains='English Willow').first()
    cricket_balls = Equipment.objects.filter(name__icontains='Leather Balls').first()
    footballs = Equipment.objects.filter(name__icontains='Match Footballs').first()
    shuttles = Equipment.objects.filter(name__icontains='Shuttlecock').first()

    if coach_u and org1:
        # Issue 1: Pending Org Review
        if cricket_bat:
            EquipmentIssue.objects.get_or_create(
                equipment=cricket_bat,
                requested_by=coach_u,
                organization=org1,
                status='PENDING_ORG',
                defaults={
                    'quantity': 2,
                    'expected_return': today + datetime.timedelta(days=7),
                    'remarks': 'Required for opening batsmen net session practice',
                }
            )

        # Issue 2: Forwarded to Admin (Pending Admin Approval)
        if cricket_balls:
            EquipmentIssue.objects.get_or_create(
                equipment=cricket_balls,
                requested_by=coach_u,
                organization=org1,
                status='PENDING_ADMIN',
                defaults={
                    'quantity': 4,
                    'expected_return': today + datetime.timedelta(days=5),
                    'remarks': 'For official weekend tournament match',
                    'admin_remarks': 'Recommended by GTU State Athletic Federation coordinator.',
                }
            )

        # Issue 3: Approved / Issued
        if footballs:
            EquipmentIssue.objects.get_or_create(
                equipment=footballs,
                requested_by=coach_u,
                organization=org2,
                status='APPROVED',
                defaults={
                    'quantity': 3,
                    'expected_return': today + datetime.timedelta(days=3),
                    'remarks': 'Collegiate championship group stage matches',
                    'admin_remarks': 'Approved by Sports Complex Director.',
                }
            )

        # Issue 4: Returned
        if shuttles:
            EquipmentIssue.objects.get_or_create(
                equipment=shuttles,
                requested_by=coach_u,
                organization=org3,
                status='RETURNED',
                defaults={
                    'quantity': 5,
                    'expected_return': today - datetime.timedelta(days=1),
                    'returned_date': today - datetime.timedelta(days=1),
                    'remarks': 'Inter-Department Badminton Open drills',
                    'admin_remarks': 'Returned in sound condition.',
                }
            )
        print("  [+] Equipment lifecycle requests seeded across workflow stages.")

    print("[SUCCESS] All enhancements successfully seeded into database!")

if __name__ == '__main__':
    run()

