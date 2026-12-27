from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
import datetime
from django.utils import timezone
from .models import (
    UserProfile, RoleChoices, Sport, Team, PlayerDetail,
    Tournament, Match, Attendance, FacilityBooking,
    Equipment, EquipmentIssue, Certificate, Notification, Feedback,
    Organization, CoachHistory, PlayerTestReport
)

class SportsComplexRBACAndIntegrationTests(TestCase):
    def setUp(self):
        self.client = APIClient()

        # 1. Admin User
        self.admin_user = User.objects.create_superuser(
            username='admin_test',
            email='admin@test.com',
            password='Password@123',
            first_name='Admin',
            last_name='User'
        )
        self.admin_profile = UserProfile.objects.create(
            user=self.admin_user,
            role=RoleChoices.ADMIN,
            phone='9999999999'
        )

        # 2. Coach User
        self.coach_user = User.objects.create_user(
            username='coach_test',
            email='coach@test.com',
            password='Password@123',
            first_name='Rahul',
            last_name='Coach'
        )
        self.coach_profile = UserProfile.objects.create(
            user=self.coach_user,
            role=RoleChoices.COACH,
            phone='8888888888'
        )

        # 3. Organization Coordinator User A
        self.org_user = User.objects.create_user(
            username='org_test',
            email='org@test.com',
            password='Password@123',
            first_name='Amit',
            last_name='Organizer'
        )
        self.org_profile = UserProfile.objects.create(
            user=self.org_user,
            role=RoleChoices.ORGANIZER,
            phone='7777777777'
        )

        # 4. Organization Coordinator User B (for cross-org isolation tests)
        self.org_user_b = User.objects.create_user(
            username='org_test_b',
            email='org_b@test.com',
            password='Password@123',
            first_name='Bhavin',
            last_name='Coordinator'
        )
        self.org_profile_b = UserProfile.objects.create(
            user=self.org_user_b,
            role=RoleChoices.ORGANIZER,
            phone='6666666666'
        )

        # 5. Player User A
        self.player_user = User.objects.create_user(
            username='player_test',
            email='player@test.com',
            password='Password@123',
            first_name='Sahil',
            last_name='Player'
        )
        self.player_profile = UserProfile.objects.create(
            user=self.player_user,
            role=RoleChoices.PLAYER,
            phone='5555555555'
        )

        # 6. Player User B (for cross-player isolation tests)
        self.player_user_b = User.objects.create_user(
            username='player_test_b',
            email='player_b@test.com',
            password='Password@123',
            first_name='Rohit',
            last_name='PlayerB'
        )
        self.player_profile_b = UserProfile.objects.create(
            user=self.player_user_b,
            role=RoleChoices.PLAYER,
            phone='4444444444'
        )

        # Sports and Teams
        self.cricket = Sport.objects.create(
            name='Cricket',
            category='Outdoor',
            description='Bat and ball game',
            icon='cricket'
        )

        self.team_a = Team.objects.create(
            name='GTU Titans',
            sport=self.cricket,
            coach=self.coach_user,
            captain=self.player_user,
            wins=5,
            losses=1
        )

        self.player_detail = PlayerDetail.objects.create(
            user=self.player_user,
            sport=self.cricket,
            team=self.team_a,
            position='Top-Order Batsman',
            jersey_number=18,
            matches_played=12,
            fitness_score=94
        )

        self.tournament = Tournament.objects.create(
            title='Annual GTU Sports Trophy 2026',
            sport=self.cricket,
            start_date=datetime.date.today(),
            end_date=datetime.date.today() + datetime.timedelta(days=7),
            venue='Main Stadium Ground',
            status='ONGOING'
        )

        self.match = Match.objects.create(
            tournament=self.tournament,
            sport=self.cricket,
            team_a=self.team_a,
            team_b=self.team_a,
            match_date=timezone.now() + datetime.timedelta(days=1),
            venue='Pitch 1',
            status='SCHEDULED',
            score_team_a='0/0',
            score_team_b='0/0',
            current_detail='Scheduled match'
        )

        self.equipment = Equipment.objects.create(
            name='SG Cricket Bat - English Willow',
            sport=self.cricket,
            total_quantity=10,
            available_quantity=10,
            condition='EXCELLENT',
            storage_location='Rack A1'
        )

        # Organizations
        self.org_a = Organization.objects.create(
            name='Gujarat Inter-College Board',
            coordinator=self.org_user,
            city='Ahmedabad'
        )

        self.org_b = Organization.objects.create(
            name='Saurashtra Athletic Federation',
            coordinator=self.org_user_b,
            city='Rajkot'
        )

    # ==================== RBAC & AUTHENTICATION TESTS ====================

    def test_login_success_for_all_roles(self):
        """Verifies JWT login returns valid token and normalized role for all 4 roles."""
        for u, role in [
            (self.admin_user, 'ADMIN'),
            (self.coach_user, 'COACH'),
            (self.org_user, 'ORGANIZER'),
            (self.player_user, 'PLAYER'),
        ]:
            res = self.client.post('/api/auth/login/', {'username': u.username, 'password': 'Password@123'}, format='json')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertIn('access', res.data)
            self.assertEqual(res.data['user']['role'], role)

    def test_login_failure_invalid_credentials(self):
        """Verifies invalid password returns 401 Unauthorized."""
        res = self.client.post('/api/auth/login/', {'username': 'admin_test', 'password': 'WrongPassword'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_fresh_browser_no_token_returns_guest(self):
        """Verifies that an unauthenticated client visiting /api/auth/me/ gets is_authenticated: False and NEVER admin."""
        res = self.client.get('/api/auth/me/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertFalse(res.data['is_authenticated'])
        self.assertIsNone(res.data['user'])

    def test_expired_or_invalid_token_rejected(self):
        """Verifies forged or malformed Bearer tokens return 401 Unauthorized."""
        self.client.credentials(HTTP_AUTHORIZATION='Bearer forged.invalid.token')
        res = self.client.get('/api/equipment/')
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_public_registration_role_escalation_rejected(self):
        """Verifies that public registration attempting ADMIN is rejected."""
        res = self.client.post('/api/auth/register/', {
            'username': 'hacker_admin',
            'email': 'admin@gtu.ac.in',
            'password': 'Password@123',
            'role': 'ADMIN',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(User.objects.filter(username='hacker_admin').exists())

    def test_public_registration_player_success(self):
        """Verifies legitimate public registration succeeds for PLAYER."""
        res = self.client.post('/api/auth/register/', {
            'username': 'legit_athlete',
            'email': 'athlete@gtu.ac.in',
            'password': 'Password@123',
            'first_name': 'Kathan',
            'last_name': 'Patel',
            'role': 'PLAYER',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(username='legit_athlete')
        self.assertEqual(user.profile.role, 'PLAYER')

    def test_public_registration_coach_and_org_success(self):
        """Verifies public registration for COACH and ORGANIZER succeeds."""
        # 1. Coach Registration
        res_c = self.client.post('/api/auth/register/', {
            'username': 'new_coach_user',
            'email': 'coach_new@gtu.ac.in',
            'password': 'Password@123',
            'first_name': 'Vikram',
            'last_name': 'Coach',
            'role': 'COACH',
            'specialization': 'Cricket Pace Bowling'
        }, format='json')
        self.assertEqual(res_c.status_code, status.HTTP_201_CREATED)
        u_coach = User.objects.get(username='new_coach_user')
        self.assertEqual(u_coach.profile.role, RoleChoices.COACH)
        self.assertTrue(CoachHistory.objects.filter(coach=u_coach).exists())

        # 2. Organizer Registration
        res_o = self.client.post('/api/auth/register/', {
            'username': 'new_org_user',
            'email': 'org_new@gtu.ac.in',
            'password': 'Password@123',
            'first_name': 'Suresh',
            'last_name': 'Secretary',
            'role': 'ORGANIZER',
            'organization_name': 'Suresh Sports Council'
        }, format='json')
        self.assertEqual(res_o.status_code, status.HTTP_201_CREATED)
        u_org = User.objects.get(username='new_org_user')
        self.assertEqual(u_org.profile.role, RoleChoices.ORGANIZER)
        self.assertTrue(Organization.objects.filter(coordinator=u_org).exists())

    def test_anonymous_write_requests_return_401(self):
        """Verifies anonymous clients cannot perform mutations on protected resources."""
        # 1. Equipment creation
        res1 = self.client.post('/api/equipment/', {'name': 'New Ball', 'total_quantity': 5}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_401_UNAUTHORIZED)

        # 2. Facility booking
        res2 = self.client.post('/api/bookings/', {'facility_name': 'Oval', 'booking_date': '2026-11-10'}, format='json')
        self.assertEqual(res2.status_code, status.HTTP_401_UNAUTHORIZED)

        # 3. Attendance bulk save
        res3 = self.client.post('/api/attendance/bulk_save/', {'records': []}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_401_UNAUTHORIZED)

        # 4. Organization creation
        res4 = self.client.post('/api/organizations/', {'name': 'Rogue Org'}, format='json')
        self.assertEqual(res4.status_code, status.HTTP_401_UNAUTHORIZED)

        # 5. Add candidate
        res5 = self.client.post('/api/auth/add-candidate/', {'username': 'rogue_user'}, format='json')
        self.assertEqual(res5.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_player_cannot_add_equipment_approve_requests_book_ground_or_create_users(self):
        """Verifies PLAYER role restrictions."""
        self.client.force_authenticate(user=self.player_user)

        # Cannot add equipment
        res1 = self.client.post('/api/equipment/', {'name': 'Test Mat', 'sport': self.cricket.id, 'total_quantity': 5}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_403_FORBIDDEN)

        # Cannot book ground
        res2 = self.client.post('/api/bookings/', {'facility_name': 'Badminton Court', 'booking_date': '2026-11-10', 'start_time': '10:00:00', 'end_time': '12:00:00'}, format='json')
        self.assertEqual(res2.status_code, status.HTTP_403_FORBIDDEN)

        # Cannot add candidate accounts
        res3 = self.client.post('/api/auth/add-candidate/', {'username': 'new_candidate', 'role': 'PLAYER'}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_403_FORBIDDEN)

    def test_coach_cannot_book_ground_change_inventory_or_approve_final_equipment(self):
        """Verifies COACH role restrictions and allowed actions."""
        self.client.force_authenticate(user=self.coach_user)

        # Coach CANNOT book ground
        res1 = self.client.post('/api/bookings/', {'facility_name': 'Cricket Oval', 'booking_date': '2026-11-10', 'start_time': '09:00:00', 'end_time': '12:00:00'}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_403_FORBIDDEN)

        # Coach CANNOT add equipment to inventory
        res2 = self.client.post('/api/equipment/', {'name': 'New Stumps', 'sport': self.cricket.id, 'total_quantity': 4}, format='json')
        self.assertEqual(res2.status_code, status.HTTP_403_FORBIDDEN)

        # Coach CANNOT toggle stock
        res3 = self.client.post(f'/api/equipment/{self.equipment.id}/toggle_stock/', {'in_stock': False}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_403_FORBIDDEN)

        # Coach CANNOT add an ADMIN candidate
        res4 = self.client.post('/api/auth/add-candidate/', {'username': 'coach_elevated_admin', 'role': 'ADMIN'}, format='json')
        self.assertEqual(res4.status_code, status.HTTP_403_FORBIDDEN)

        # Coach CAN add a PLAYER candidate
        res5 = self.client.post('/api/auth/add-candidate/', {
            'username': 'coach_added_player',
            'first_name': 'Mohit',
            'last_name': 'Sharma',
            'role': 'PLAYER',
            'password': 'Password@123'
        }, format='json')
        self.assertEqual(res5.status_code, status.HTTP_201_CREATED)

    def test_organization_cannot_create_or_remove_organization_or_change_admin_stock(self):
        """Verifies ORGANIZER role restrictions."""
        self.client.force_authenticate(user=self.org_user)

        # Organization CANNOT create an Organization
        res1 = self.client.post('/api/organizations/', {'name': 'Illegal Org'}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_403_FORBIDDEN)

        # Organization CANNOT delete an Organization
        res2 = self.client.delete(f'/api/organizations/{self.org_b.id}/')
        self.assertEqual(res2.status_code, status.HTTP_403_FORBIDDEN)

        # Organization CANNOT toggle equipment stock
        res3 = self.client.post(f'/api/equipment/{self.equipment.id}/toggle_stock/', {'in_stock': False}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_403_FORBIDDEN)

        # Organization CAN book ground
        res4 = self.client.post('/api/bookings/', {
            'facility_name': 'Main Stadium Turf',
            'facility_type': 'Turf',
            'booking_date': '2026-11-15',
            'start_time': '09:00:00',
            'end_time': '12:00:00',
            'purpose': 'Inter-College Cup'
        }, format='json')
        self.assertEqual(res4.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res4.data['booked_by'], self.org_user.id)

    def test_organization_isolation_and_private_data(self):
        """Verifies Organization A cannot appoint coach to Organization B."""
        self.client.force_authenticate(user=self.org_user)

        # Org A attempts to appoint coach on Org B -> 403 Forbidden
        res = self.client.post(f'/api/organizations/{self.org_b.id}/assign_coach/', {'coach_id': self.coach_user.id}, format='json')
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

        # Org A can appoint coach on their own Org A
        res_ok = self.client.post(f'/api/organizations/{self.org_a.id}/assign_coach/', {'coach_id': self.coach_user.id}, format='json')
        self.assertEqual(res_ok.status_code, status.HTTP_200_OK)

    def test_spoofed_query_parameters_do_not_reveal_private_data(self):
        """Verifies spoofed ?role=ADMIN or ?user=1 query parameters are ignored."""
        # Create private admin notification
        admin_notif = Notification.objects.create(
            recipient=self.admin_user,
            target_role='ADMIN',
            title='Confidential Financial Audit',
            message='Annual equipment budget deficit details.'
        )

        # Create private admin feedback
        admin_fb = Feedback.objects.create(
            user=self.admin_user,
            name='Director Mehta',
            email='director@gtu.ac.in',
            target_role='ADMIN',
            sender_role='ORGANIZER',
            subject='Confidential Syndicate Inquiry',
            message='Audit details for committee only.'
        )

        # 1. Unauthenticated client sends ?role=ADMIN
        res_unauth = self.client.get('/api/feedback/?role=ADMIN')
        self.assertEqual(res_unauth.status_code, status.HTTP_401_UNAUTHORIZED)

        # 2. Player client sends ?role=ADMIN&user=1
        self.client.force_authenticate(user=self.player_user)
        res_player_fb = self.client.get(f'/api/feedback/?role=ADMIN&user={self.admin_user.id}')
        self.assertEqual(res_player_fb.status_code, status.HTTP_200_OK)
        # Must NOT contain the confidential inquiry
        fb_ids = [item['id'] for item in res_player_fb.data]
        self.assertNotIn(admin_fb.id, fb_ids)

        res_player_notif = self.client.get(f'/api/notifications/?role=ADMIN&user={self.admin_user.id}')
        self.assertEqual(res_player_notif.status_code, status.HTTP_200_OK)
        notif_ids = [item['id'] for item in res_player_notif.data]
        self.assertNotIn(admin_notif.id, notif_ids)

    # ==================== EXISTING MODULE TESTS UPDATED FOR RBAC ====================

    def test_tc06_get_sports_list(self):
        res = self.client.get('/api/sports/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(res.data), 1)

    def test_tc07_player_profile_details(self):
        res = self.client.get(f'/api/players/{self.player_detail.id}/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['jersey_number'], 18)

    def test_tc08_match_live_score_update(self):
        self.client.force_authenticate(user=self.coach_user)
        payload = {
            'status': 'LIVE',
            'score_team_a': '142/3 (16.2 ov)',
            'score_team_b': 'Yet to Bat',
            'current_detail': 'Rahul Prajapati batting on 54*(38)'
        }
        res = self.client.post(f'/api/matches/{self.match.id}/update_score/', payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.match.refresh_from_db()
        self.assertEqual(self.match.status, 'LIVE')

    def test_tc09_create_facility_booking_and_admin_approval(self):
        self.client.force_authenticate(user=self.org_user)
        payload = {
            'facility_name': 'Indoor Badminton Court 1',
            'facility_type': 'Indoor Hall',
            'booking_date': str(datetime.date.today() + datetime.timedelta(days=2)),
            'start_time': '16:00:00',
            'end_time': '18:00:00',
            'purpose': 'Inter-college doubles practice match'
        }
        res = self.client.post('/api/bookings/', payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        booking_id = res.data['id']

        # Admin approves
        self.client.force_authenticate(user=self.admin_user)
        status_res = self.client.post(f'/api/bookings/{booking_id}/change_status/', {'status': 'APPROVED', 'remarks': 'Slot confirmed'}, format='json')
        self.assertEqual(status_res.status_code, status.HTTP_200_OK)
        self.assertEqual(status_res.data['status'], 'APPROVED')

    def test_tc11_equipment_issue_workflow(self):
        self.client.force_authenticate(user=self.coach_user)
        issue_payload = {
            'equipment': self.equipment.id,
            'quantity': 2,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=3)),
            'remarks': 'For official tournament'
        }
        res = self.client.post('/api/equipment-issues/', issue_payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        issue_id = res.data['id']

        # Approve and check quantity decrease (Admin only)
        self.client.force_authenticate(user=self.admin_user)
        self.client.post(f'/api/equipment-issues/{issue_id}/change_status/', {'status': 'APPROVED'}, format='json')
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 8)

        # Return and check quantity restored
        self.client.post(f'/api/equipment-issues/{issue_id}/change_status/', {'status': 'RETURNED'}, format='json')
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 10)

    def test_tc12_certificate_generation_and_verification(self):
        cert = Certificate.objects.create(
            certificate_code='GTU-SCMS-2026-CHAMP-01',
            player=self.player_user,
            tournament=self.tournament,
            title='Certificate of Excellence',
            achievement='Best Batsman Award',
            event_name='GTU Inter-College Championship'
        )

        res_valid = self.client.get('/api/certificates/verify/?code=GTU-SCMS-2026-CHAMP-01')
        self.assertEqual(res_valid.status_code, status.HTTP_200_OK)
        self.assertTrue(res_valid.data['verified'])

        res_invalid = self.client.get('/api/certificates/verify/?code=INVALID-CODE-999')
        self.assertEqual(res_invalid.status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(res_invalid.data['verified'])

    def test_tc13_attendance_logging_and_summary(self):
        self.client.force_authenticate(user=self.coach_user)
        att = Attendance.objects.create(
            player=self.player_user,
            coach=self.coach_user,
            date=datetime.date.today(),
            status='PRESENT',
            session_type='MORNING_DRILL',
            remarks='On time and completed drill'
        )
        self.assertEqual(att.status, 'PRESENT')

        res = self.client.get('/api/attendance/summary/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn('total_records', res.data)

    def test_tc14_submit_feedback_and_reply(self):
        self.client.force_authenticate(user=self.player_user)
        payload = {
            'name': 'Sahil Player',
            'email': 'player@test.com',
            'category': 'GROUND',
            'target_role': 'ADMIN',
            'subject': 'Ground Grass Trimming Needed for Pitch 2',
            'message': 'Outfield grass is slightly long before Saturday match.'
        }
        res = self.client.post('/api/feedback/', payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        fb_id = res.data['id']

        # Admin replies
        self.client.force_authenticate(user=self.admin_user)
        reply_res = self.client.post(f'/api/feedback/{fb_id}/reply/', {'admin_reply': 'Groundsman instructed to mow on Friday.', 'status': 'RESOLVED'}, format='json')
        self.assertEqual(reply_res.status_code, status.HTTP_200_OK)
        self.assertEqual(reply_res.data['status'], 'RESOLVED')

    def test_tc16_dashboard_statistics(self):
        res = self.client.get('/api/dashboard-stats/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn('total_players', res.data)
        self.assertIn('total_teams', res.data)

    # ==================== EQUIPMENT MANAGEMENT MODULE SPECIFIC TESTS ====================

    def test_eq01_admin_adds_equipment_for_sports(self):
        """Verifies Admin can add equipment for each sport dynamically."""
        self.client.force_authenticate(user=self.admin_user)
        football = Sport.objects.create(name='Football', category='Outdoor')
        payload = {
            'name': 'Match Football (Size 5)',
            'sport': football.id,
            'total_quantity': 20,
            'available_quantity': 20,
            'condition': 'EXCELLENT',
            'storage_location': 'Bin F1'
        }
        res = self.client.post('/api/equipment/', payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res.data['name'], 'Match Football (Size 5)')
        self.assertEqual(res.data['total_quantity'], 20)
        self.assertEqual(res.data['sport_name'], 'Football')

    def test_eq02_admin_edits_details_and_toggles_stock(self):
        """Verifies Admin can edit details, adjust stock, and toggle in/out of stock."""
        self.client.force_authenticate(user=self.admin_user)
        # Edit details
        patch_payload = {
            'total_quantity': 15,
            'available_quantity': 15,
            'condition': 'GOOD',
            'storage_location': 'Rack A2 Updated'
        }
        res = self.client.patch(f'/api/equipment/{self.equipment.id}/', patch_payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.total_quantity, 15)
        self.assertEqual(self.equipment.storage_location, 'Rack A2 Updated')

        # Toggle out of stock
        res_toggle_out = self.client.post(f'/api/equipment/{self.equipment.id}/toggle_stock/', {'in_stock': False}, format='json')
        self.assertEqual(res_toggle_out.status_code, status.HTTP_200_OK)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 0)

        # Toggle in stock
        res_toggle_in = self.client.post(f'/api/equipment/{self.equipment.id}/toggle_stock/', {'in_stock': True}, format='json')
        self.assertEqual(res_toggle_in.status_code, status.HTTP_200_OK)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 15)

    def test_eq03_coach_submits_requirement_auto_records_coach_and_org(self):
        """Verifies Coach submits requirement, status is PENDING_ORG, and auto-records Coach and Org."""
        self.org_a.selected_coach = self.coach_user
        self.org_a.save()

        self.client.force_authenticate(user=self.coach_user)
        payload = {
            'equipment': self.equipment.id,
            'quantity': 3,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=5)),
            'remarks': 'Inter-college net practice requirement'
        }
        res = self.client.post('/api/equipment-issues/', payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res.data['status'], 'PENDING_ORG')
        self.assertEqual(res.data['requested_by'], self.coach_user.id)
        self.assertEqual(res.data['organization'], self.org_a.id)

    def test_eq04_coach_cannot_tamper_requested_by_or_organization(self):
        """Verifies client-provided requested_by or organization cannot hijack identity."""
        self.org_a.selected_coach = self.coach_user
        self.org_a.save()

        self.client.force_authenticate(user=self.coach_user)
        # Attempt to spoof requested_by to player_user and organization to org_b
        payload = {
            'equipment': self.equipment.id,
            'quantity': 1,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=2)),
            'requested_by': self.player_user.id,
            'organization': self.org_b.id,
        }
        res = self.client.post('/api/equipment-issues/', payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        # Must be bound to authenticated coach and org_a
        issue = EquipmentIssue.objects.get(id=res.data['id'])
        self.assertEqual(issue.requested_by, self.coach_user)
        self.assertEqual(issue.organization, self.org_a)

    def test_eq05_org_sees_only_assigned_coaches_requirements_and_forwards(self):
        """Verifies Organization sees only assigned coaches' requests and can forward to Admin."""
        self.org_a.selected_coach = self.coach_user
        self.org_a.save()

        # Coach creates issue
        self.client.force_authenticate(user=self.coach_user)
        res = self.client.post('/api/equipment-issues/', {
            'equipment': self.equipment.id,
            'quantity': 2,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=4)),
        }, format='json')
        issue_id = res.data['id']

        # Org B (different org) cannot see this issue
        self.client.force_authenticate(user=self.org_user_b)
        res_org_b = self.client.get('/api/equipment-issues/')
        self.assertEqual(res_org_b.status_code, status.HTTP_200_OK)
        issue_ids_b = [item['id'] for item in res_org_b.data]
        self.assertNotIn(issue_id, issue_ids_b)

        # Org A can see the issue
        self.client.force_authenticate(user=self.org_user)
        res_org_a = self.client.get('/api/equipment-issues/')
        self.assertEqual(res_org_a.status_code, status.HTTP_200_OK)
        issue_ids_a = [item['id'] for item in res_org_a.data]
        self.assertIn(issue_id, issue_ids_a)

        # Org A forwards to Admin
        forward_res = self.client.post(f'/api/equipment-issues/{issue_id}/change_status/', {
            'status': 'PENDING_ADMIN',
            'admin_remarks': 'Verified by Org A. Forwarding to Admin.'
        }, format='json')
        self.assertEqual(forward_res.status_code, status.HTTP_200_OK)
        self.assertEqual(forward_res.data['status'], 'PENDING_ADMIN')

    def test_eq06_admin_approves_forwarded_request_decreases_stock_once(self):
        """Verifies Admin approves forwarded request and available stock decreases once."""
        issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=3,
            expected_return=datetime.date.today() + datetime.timedelta(days=3),
            status='PENDING_ADMIN'
        )
        initial_avail = self.equipment.available_quantity

        self.client.force_authenticate(user=self.admin_user)
        res = self.client.post(f'/api/equipment-issues/{issue.id}/change_status/', {
            'status': 'APPROVED',
            'admin_remarks': 'Approved by Sports Director'
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['status'], 'APPROVED')

        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, initial_avail - 3)

    def test_eq07_insufficient_stock_or_damaged_equipment_approval_denied(self):
        """Verifies approval is blocked if quantity exceeds stock or item is damaged."""
        # 1. Insufficient stock
        excess_issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=50,  # exceeds available 10
            expected_return=datetime.date.today() + datetime.timedelta(days=3),
            status='PENDING_ADMIN'
        )
        self.client.force_authenticate(user=self.admin_user)
        res_excess = self.client.post(f'/api/equipment-issues/{excess_issue.id}/change_status/', {'status': 'APPROVED'}, format='json')
        self.assertEqual(res_excess.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('insufficient', str(res_excess.data).lower())

        # 2. Damaged condition
        self.equipment.condition = 'DAMAGED'
        self.equipment.save()
        normal_issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=1,
            expected_return=datetime.date.today() + datetime.timedelta(days=3),
            status='PENDING_ADMIN'
        )
        res_damaged = self.client.post(f'/api/equipment-issues/{normal_issue.id}/change_status/', {'status': 'APPROVED'}, format='json')
        self.assertEqual(res_damaged.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('DAMAGED', str(res_damaged.data))

    def test_eq08_approving_twice_does_not_double_decrease(self):
        """Verifies repeating approval does not deduct stock a second time."""
        issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=2,
            expected_return=datetime.date.today() + datetime.timedelta(days=3),
            status='PENDING_ADMIN'
        )
        self.client.force_authenticate(user=self.admin_user)
        # First approval
        res1 = self.client.post(f'/api/equipment-issues/{issue.id}/change_status/', {'status': 'APPROVED'}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_200_OK)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 8)

        # Repeated approval attempt -> 400 Bad Request
        res2 = self.client.post(f'/api/equipment-issues/{issue.id}/change_status/', {'status': 'APPROVED'}, format='json')
        self.assertEqual(res2.status_code, status.HTTP_400_BAD_REQUEST)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 8)  # Must remain 8, not 6

    def test_eq09_returning_restores_stock_and_stores_date_idempotent(self):
        """Verifies returning restores stock and sets returned_date; double return is rejected."""
        issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=2,
            expected_return=datetime.date.today() + datetime.timedelta(days=3),
            status='APPROVED'
        )
        self.equipment.available_quantity = 8
        self.equipment.save()

        self.client.force_authenticate(user=self.admin_user)
        # Return equipment
        res1 = self.client.post(f'/api/equipment-issues/{issue.id}/change_status/', {'status': 'RETURNED'}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_200_OK)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 10)
        issue.refresh_from_db()
        self.assertEqual(issue.status, 'RETURNED')
        self.assertIsNotNone(issue.returned_date)

        # Second return call -> 400 Bad Request
        res2 = self.client.post(f'/api/equipment-issues/{issue.id}/change_status/', {'status': 'RETURNED'}, format='json')
        self.assertEqual(res2.status_code, status.HTTP_400_BAD_REQUEST)
        self.equipment.refresh_from_db()
        self.assertEqual(self.equipment.available_quantity, 10)  # Must remain 10, not 12

    def test_eq10_invalid_quantities_and_past_dates_rejected(self):
        """Verifies zero, negative, or past dates are rejected."""
        self.client.force_authenticate(user=self.coach_user)
        # Zero quantity
        res_zero = self.client.post('/api/equipment-issues/', {
            'equipment': self.equipment.id,
            'quantity': 0,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=1)),
        }, format='json')
        self.assertEqual(res_zero.status_code, status.HTTP_400_BAD_REQUEST)

        # Negative quantity
        res_neg = self.client.post('/api/equipment-issues/', {
            'equipment': self.equipment.id,
            'quantity': -5,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=1)),
        }, format='json')
        self.assertEqual(res_neg.status_code, status.HTTP_400_BAD_REQUEST)

        # Past return date
        res_past = self.client.post('/api/equipment-issues/', {
            'equipment': self.equipment.id,
            'quantity': 1,
            'expected_return': str(datetime.date.today() - datetime.timedelta(days=2)),
        }, format='json')
        self.assertEqual(res_past.status_code, status.HTTP_400_BAD_REQUEST)

    def test_eq11_unauthorized_roles_cannot_modify_central_inventory(self):
        """Verifies Players, Coaches, and Organizers cannot modify central equipment inventory."""
        for u in [self.player_user, self.coach_user, self.org_user]:
            self.client.force_authenticate(user=u)
            res = self.client.post('/api/equipment/', {'name': 'Illegal Item', 'sport': self.cricket.id, 'total_quantity': 5}, format='json')
            self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

    def test_eq12_nonexistent_equipment_rejected(self):
        """Verifies submitting a non-existent equipment ID returns 400, never silently linking to equipment 1."""
        self.client.force_authenticate(user=self.coach_user)
        res = self.client.post('/api/equipment-issues/', {
            'equipment': 999999,
            'quantity': 1,
            'expected_return': str(datetime.date.today() + datetime.timedelta(days=2)),
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    # ==================== UPGRADE SUITE: SEARCH, ORG/COACH, ATTENDANCE, BOOKING, INQUIRIES ====================

    def test_upg01_search_system_returns_real_records(self):
        """Verifies search endpoint queries real database records without fake mock values."""
        # 1. Search for Player
        res_p = self.client.get('/api/search/?q=Sahil')
        self.assertEqual(res_p.status_code, status.HTTP_200_OK)
        self.assertTrue(any(item['type'] == 'PLAYER' and item['name'] == 'Sahil Player' for item in res_p.data))
        player_item = next(item for item in res_p.data if item['type'] == 'PLAYER')
        self.assertEqual(player_item['jersey'], 18)
        self.assertEqual(player_item['sport'], 'Cricket')

        # 2. Search for Coach
        res_c = self.client.get('/api/search/?q=Rahul')
        self.assertEqual(res_c.status_code, status.HTTP_200_OK)
        self.assertTrue(any(item['type'] == 'COACH' and 'Rahul' in item['name'] for item in res_c.data))
        coach_item = next(item for item in res_c.data if item['type'] == 'COACH')
        self.assertIn('teamsLedCount', coach_item)
        self.assertIn('winPercentage', coach_item)

        # 3. Search for Organization
        res_o = self.client.get('/api/search/?q=Gujarat')
        self.assertEqual(res_o.status_code, status.HTTP_200_OK)
        self.assertTrue(any(item['type'] == 'ORGANIZATION' and 'Gujarat' in item['name'] for item in res_o.data))

    def test_upg02_organization_admin_crud_and_coordinator_account(self):
        """Verifies Admin can create an Organization with coordinator identity, and delete an Organization."""
        self.client.force_authenticate(user=self.admin_user)
        # Create Organization
        create_res = self.client.post('/api/organizations/', {
            'name': 'Baroda Collegiate Sports Union',
            'city': 'Vadodara',
            'coordinator_name': 'Dr. Kiren Patel',
            'coordinator_username': 'org_baroda',
            'password': 'temp123',
            'email': 'baroda@gtusports.edu',
            'phone': '+91 98980 12345'
        }, format='json')
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        new_org_id = create_res.data['id']

        # Verify created coordinator account exists and can sign in
        coord_user = User.objects.filter(username='org_baroda').first()
        self.assertIsNotNone(coord_user)
        self.assertEqual(coord_user.profile.role, RoleChoices.ORGANIZER)

        # Delete Organization
        del_res = self.client.delete(f'/api/organizations/{new_org_id}/')
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Organization.objects.filter(id=new_org_id).exists())

    def test_upg03_coach_selection_persistence_and_role_validation(self):
        """Verifies Organization can appoint coach, rejects non-coach users, and allows unappointing."""
        self.client.force_authenticate(user=self.org_user)

        # 1. Appoint Coach Rahul to Organization A
        res_appoint = self.client.post(f'/api/organizations/{self.org_a.id}/assign_coach/', {
            'coach_id': self.coach_user.id
        }, format='json')
        self.assertEqual(res_appoint.status_code, status.HTTP_200_OK)
        self.org_a.refresh_from_db()
        self.assertEqual(self.org_a.selected_coach, self.coach_user)

        # 2. Reject appointing a PLAYER as Coach
        res_invalid = self.client.post(f'/api/organizations/{self.org_a.id}/assign_coach/', {
            'coach_id': self.player_user.id
        }, format='json')
        self.assertEqual(res_invalid.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('must be a Coach', res_invalid.data['error'])

        # 3. Unappoint Coach (coach_id: null)
        res_clear = self.client.post(f'/api/organizations/{self.org_a.id}/assign_coach/', {
            'coach_id': None
        }, format='json')
        self.assertEqual(res_clear.status_code, status.HTTP_200_OK)
        self.org_a.refresh_from_db()
        self.assertIsNone(self.org_a.selected_coach)

    def test_upg04_attendance_round_figure_and_validation(self):
        """Verifies integer round-figure match attendance, exceeding/negative validation, and role limits."""
        self.client.force_authenticate(user=self.coach_user)

        # 1. Valid bulk attendance: 5 scheduled, player plays 3
        valid_payload = {
            'date': str(datetime.date.today()),
            'matches_scheduled': 5,
            'records': [
                {
                    'player_id': self.player_user.id,
                    'matches_played': 3,
                    'drills_attended': 4,
                    'practice_matches': 2,
                    'selection_status': 'SELECTED',
                    'remarks': 'Played 3 of 5 scheduled matches'
                }
            ]
        }
        res_save = self.client.post('/api/attendance/bulk_save/', valid_payload, format='json')
        self.assertEqual(res_save.status_code, status.HTTP_200_OK)
        att = Attendance.objects.get(player=self.player_user, date=datetime.date.today())
        self.assertEqual(att.matches_scheduled, 5)
        self.assertEqual(att.matches_played, 3)
        self.assertEqual(att.coach, self.coach_user)

        # 2. Invalid attendance: matches_played (6) > matches_scheduled (5)
        invalid_payload = {
            'date': str(datetime.date.today()),
            'matches_scheduled': 5,
            'records': [
                {
                    'player_id': self.player_user.id,
                    'matches_played': 6,
                    'drills_attended': 2,
                }
            ]
        }
        res_excess = self.client.post('/api/attendance/bulk_save/', invalid_payload, format='json')
        self.assertEqual(res_excess.status_code, status.HTTP_400_BAD_REQUEST)

        # 3. Negative matches played rejected
        neg_payload = {
            'date': str(datetime.date.today()),
            'matches_scheduled': 5,
            'records': [{'player_id': self.player_user.id, 'matches_played': -1}]
        }
        res_neg = self.client.post('/api/attendance/bulk_save/', neg_payload, format='json')
        self.assertEqual(res_neg.status_code, status.HTTP_400_BAD_REQUEST)

        # 4. Player cannot record attendance
        self.client.force_authenticate(user=self.player_user)
        res_player = self.client.post('/api/attendance/bulk_save/', valid_payload, format='json')
        self.assertEqual(res_player.status_code, status.HTTP_403_FORBIDDEN)

    def test_upg05_ground_booking_exclusive_to_organizer(self):
        """Verifies only ORGANIZER can book grounds; Coach and Player are rejected with 403."""
        booking_payload = {
            'facility_name': 'Synthetic Football Astro Turf A',
            'facility_type': 'Outdoor Turf',
            'booking_date': str(datetime.date.today() + datetime.timedelta(days=4)),
            'start_time': '08:00:00',
            'end_time': '11:00:00',
            'purpose': 'Zonal League Semi-Final Match'
        }

        # 1. Coach attempt -> 403 Forbidden
        self.client.force_authenticate(user=self.coach_user)
        res_coach = self.client.post('/api/bookings/', booking_payload, format='json')
        self.assertEqual(res_coach.status_code, status.HTTP_403_FORBIDDEN)

        # 2. Player attempt -> 403 Forbidden
        self.client.force_authenticate(user=self.player_user)
        res_player = self.client.post('/api/bookings/', booking_payload, format='json')
        self.assertEqual(res_player.status_code, status.HTTP_403_FORBIDDEN)

        # 3. Organizer attempt -> 201 Created and booked_by is org_user
        self.client.force_authenticate(user=self.org_user)
        res_org = self.client.post('/api/bookings/', booking_payload, format='json')
        self.assertEqual(res_org.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res_org.data['booked_by'], self.org_user.id)

    def test_upg06_inquiry_hierarchy_routing(self):
        """Verifies inquiries route according to upgrade hierarchy: Coach->Org, Org->Admin, Player->Coach/Org."""
        # 1. Coach inquiry -> target forced to ORGANIZER
        self.client.force_authenticate(user=self.coach_user)
        res_coach = self.client.post('/api/feedback/', {
            'name': 'Coach Rahul',
            'email': 'coach@test.com',
            'subject': 'Ball replenishment request',
            'message': 'Need fresh balls for morning session',
            'target_role': 'ADMIN'  # Attempting to bypass to ADMIN
        }, format='json')
        self.assertEqual(res_coach.status_code, status.HTTP_201_CREATED)
        fb_coach = Feedback.objects.get(id=res_coach.data['id'])
        self.assertEqual(fb_coach.target_role, 'ORGANIZER')  # Enforced to ORGANIZER

        # 2. Organizer inquiry -> target forced to ADMIN
        self.client.force_authenticate(user=self.org_user)
        res_org = self.client.post('/api/feedback/', {
            'name': 'Amit Organizer',
            'email': 'org@test.com',
            'subject': 'Tournament sanction request',
            'message': 'Requesting approval for university cup',
            'target_role': 'COACH'  # Attempting to send to COACH
        }, format='json')
        self.assertEqual(res_org.status_code, status.HTTP_201_CREATED)
        fb_org = Feedback.objects.get(id=res_org.data['id'])
        self.assertEqual(fb_org.target_role, 'ADMIN')  # Enforced to ADMIN

        # 3. Player inquiry -> can be sent to COACH or ORGANIZER
        self.client.force_authenticate(user=self.player_user)
        res_pl_coach = self.client.post('/api/feedback/', {
            'name': 'Sahil Player',
            'email': 'player@test.com',
            'subject': 'Batting stance advice',
            'message': 'Coach, can we review my backlift?',
            'target_role': 'COACH'
        }, format='json')
        self.assertEqual(res_pl_coach.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res_pl_coach.data['target_role'], 'COACH')

    # ==================== MANDATORY SECURITY NEGATIVE TESTS ====================

    def test_sec01_player_cross_user_isolation(self):
        """Verifies Player cannot read another user's private attendance, test reports, inquiries, or equipment requests."""
        # Setup private data for Player B
        att_b = Attendance.objects.create(
            player=self.player_user_b,
            coach=self.coach_user,
            date=datetime.date.today(),
            status='PRESENT',
            matches_scheduled=5,
            matches_played=4,
            remarks='Player B private drill notes'
        )
        report_b = PlayerTestReport.objects.create(
            player=self.player_user_b,
            coach=self.coach_user,
            fitness_index=88,
            coach_remarks='Private stamina report for Player B'
        )
        inquiry_b = Feedback.objects.create(
            user=self.player_user_b,
            name='Player B',
            email='player_b@test.com',
            category='COACHING',
            subject='Confidential medical inquiry',
            message='Medical recovery advice'
        )
        coach_issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=2,
            expected_return=datetime.date.today() + datetime.timedelta(days=3),
            status='PENDING_ORG'
        )

        # Authenticate as Player A
        self.client.force_authenticate(user=self.player_user)

        # 1. Attendance query (even with ?player=player_b.id)
        res_att = self.client.get(f'/api/attendance/?player={self.player_user_b.id}')
        self.assertEqual(res_att.status_code, status.HTTP_200_OK)
        att_ids = [item['id'] for item in res_att.data]
        self.assertNotIn(att_b.id, att_ids)

        # 2. Test reports query
        res_rep = self.client.get('/api/test-reports/')
        self.assertEqual(res_rep.status_code, status.HTTP_200_OK)
        rep_ids = [item['id'] for item in res_rep.data]
        self.assertNotIn(report_b.id, rep_ids)

        # 3. Feedback inquiries query
        res_fb = self.client.get('/api/feedback/')
        self.assertEqual(res_fb.status_code, status.HTTP_200_OK)
        fb_ids = [item['id'] for item in res_fb.data]
        self.assertNotIn(inquiry_b.id, fb_ids)

        # 4. Equipment issues query
        res_eq = self.client.get('/api/equipment-issues/')
        self.assertEqual(res_eq.status_code, status.HTTP_200_OK)
        issue_ids = [item['id'] for item in res_eq.data]
        self.assertNotIn(coach_issue.id, issue_ids)

    def test_sec02_player_cannot_mutate_protected_endpoints(self):
        """Verifies Player gets 403 Forbidden on all administrative and coaching write endpoints."""
        self.client.force_authenticate(user=self.player_user)

        # Tournaments
        res1 = self.client.post('/api/tournaments/', {'title': 'Rogue Tournament', 'sport': self.cricket.id, 'start_date': '2026-11-20', 'end_date': '2026-11-25', 'venue': 'Pitch 1'}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_403_FORBIDDEN)

        # Teams
        res2 = self.client.post('/api/teams/', {'name': 'Rogue Squad', 'sport': self.cricket.id}, format='json')
        self.assertEqual(res2.status_code, status.HTTP_403_FORBIDDEN)

        # Matches
        res3 = self.client.post('/api/matches/', {'sport': self.cricket.id, 'team_a': self.team_a.id, 'team_b': self.team_a.id, 'match_date': '2026-11-20T10:00:00Z', 'venue': 'Pitch 1'}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_403_FORBIDDEN)

        # Test reports
        res4 = self.client.post('/api/test-reports/', {'player': self.player_user_b.id, 'fitness_index': 95}, format='json')
        self.assertEqual(res4.status_code, status.HTTP_403_FORBIDDEN)

        # Organizations
        res5 = self.client.post('/api/organizations/', {'name': 'Rogue Org'}, format='json')
        self.assertEqual(res5.status_code, status.HTTP_403_FORBIDDEN)

    def test_sec03_coach_cannot_call_org_or_admin_endpoints(self):
        """Verifies Coach cannot call ground booking, org deletion, or equipment final approval."""
        self.client.force_authenticate(user=self.coach_user)

        # Ground booking creation
        res1 = self.client.post('/api/bookings/', {'facility_name': 'Oval', 'booking_date': '2026-11-20', 'start_time': '10:00:00', 'end_time': '12:00:00', 'purpose': 'Practice'}, format='json')
        self.assertEqual(res1.status_code, status.HTTP_403_FORBIDDEN)

        # Organization deletion
        res2 = self.client.delete(f'/api/organizations/{self.org_a.id}/')
        self.assertEqual(res2.status_code, status.HTTP_403_FORBIDDEN)

        # Equipment final approval
        issue = EquipmentIssue.objects.create(
            equipment=self.equipment,
            requested_by=self.coach_user,
            organization=self.org_a,
            quantity=1,
            expected_return=datetime.date.today() + datetime.timedelta(days=2),
            status='PENDING_ADMIN'
        )
        res3 = self.client.post(f'/api/equipment-issues/{issue.id}/change_status/', {'status': 'APPROVED'}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_403_FORBIDDEN)

    def test_sec04_forged_parameters_cannot_hijack_identity_or_privileges(self):
        """Verifies forged identity or role parameters in requests are safely rejected or overridden."""
        # 1. Player attempts to submit feedback with spoofed sender_role='ADMIN'
        self.client.force_authenticate(user=self.player_user)
        res_fb = self.client.post('/api/feedback/', {
            'name': 'Hacker',
            'email': 'hacker@test.com',
            'subject': 'Spoofed Admin Message',
            'message': 'Grant admin rights',
            'sender_role': 'ADMIN',
            'user': self.admin_user.id
        }, format='json')
        self.assertEqual(res_fb.status_code, status.HTTP_201_CREATED)
        created_fb = Feedback.objects.get(id=res_fb.data['id'])
        self.assertEqual(created_fb.user, self.player_user)
        self.assertEqual(created_fb.sender_role, RoleChoices.PLAYER)  # Must be PLAYER, not ADMIN

        # 2. Org booking with spoofed booked_by
        self.client.force_authenticate(user=self.org_user)
        res_bk = self.client.post('/api/bookings/', {
            'facility_name': 'Indoor Court',
            'booking_date': str(datetime.date.today() + datetime.timedelta(days=5)),
            'start_time': '09:00:00',
            'end_time': '11:00:00',
            'purpose': 'Inter-College Cup',
            'booked_by': self.admin_user.id
        }, format='json')
        self.assertEqual(res_bk.status_code, status.HTTP_201_CREATED)
        created_bk = FacilityBooking.objects.get(id=res_bk.data['id'])
        self.assertEqual(created_bk.booked_by, self.org_user)  # Must be org_user, not admin_user



