from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    CustomLoginView, register_user, add_candidate, current_user, dashboard_stats, search_view,
    SportViewSet, TeamViewSet, PlayerViewSet, TournamentViewSet,
    MatchViewSet, AttendanceViewSet, FacilityBookingViewSet,
    EquipmentViewSet, EquipmentIssueViewSet, CertificateViewSet,
    NotificationViewSet, FeedbackViewSet,
    OrganizationViewSet, CoachHistoryViewSet, PlayerTestReportViewSet
)

router = DefaultRouter()
router.register(r'sports', SportViewSet)
router.register(r'teams', TeamViewSet)
router.register(r'players', PlayerViewSet)
router.register(r'tournaments', TournamentViewSet)
router.register(r'matches', MatchViewSet)
router.register(r'attendance', AttendanceViewSet)
router.register(r'bookings', FacilityBookingViewSet)
router.register(r'equipment', EquipmentViewSet)
router.register(r'equipment-issues', EquipmentIssueViewSet)
router.register(r'certificates', CertificateViewSet)
router.register(r'notifications', NotificationViewSet)
router.register(r'feedback', FeedbackViewSet)
router.register(r'organizations', OrganizationViewSet)
router.register(r'coach-history', CoachHistoryViewSet)
router.register(r'test-reports', PlayerTestReportViewSet)

urlpatterns = [
    # Auth endpoints
    path('auth/login/', CustomLoginView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register/', register_user, name='register_user'),
    path('auth/add-candidate/', add_candidate, name='add_candidate'),
    path('auth/me/', current_user, name='current_user'),

    # Summary & Search
    path('dashboard-stats/', dashboard_stats, name='dashboard_stats'),
    path('search/', search_view, name='search_api'),

    # Router endpoints
    path('', include(router.urls)),
]

