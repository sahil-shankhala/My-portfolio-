from rest_framework import permissions
from .models import RoleChoices

def get_user_role(user):
    """
    Safely resolves the user role from UserProfile.
    Normalizes legacy 'ORGANIZATION' to 'ORGANIZER'.
    Returns 'GUEST' if unauthenticated.
    """
    if not user or not user.is_authenticated:
        return 'GUEST'
    if user.is_superuser:
        return RoleChoices.ADMIN
    profile = getattr(user, 'profile', None)
    if not profile:
        return 'GUEST'
    role = profile.role
    if role in ('ORGANIZATION', 'ORGANIZER'):
        return RoleChoices.ORGANIZER
    return role


class IsAdmin(permissions.BasePermission):
    """Allows access only to authenticated Admin users."""
    message = "Administrative privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) == RoleChoices.ADMIN


class IsOrganizer(permissions.BasePermission):
    """Allows access only to authenticated Organization users."""
    message = "Organization privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) == RoleChoices.ORGANIZER


class IsCoach(permissions.BasePermission):
    """Allows access only to authenticated Coach users."""
    message = "Coach privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) == RoleChoices.COACH


class IsPlayer(permissions.BasePermission):
    """Allows access only to authenticated Player users."""
    message = "Player privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) == RoleChoices.PLAYER


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Allows read-only access (GET, HEAD, OPTIONS) to all,
    but write actions require Admin privilege.
    """
    message = "Admin privilege required for this action."

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return get_user_role(request.user) == RoleChoices.ADMIN


class IsCoachOrAdmin(permissions.BasePermission):
    """Allows access to Coach or Admin users."""
    message = "Coach or Admin privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) in (RoleChoices.ADMIN, RoleChoices.COACH)


class IsOrganizerOrAdmin(permissions.BasePermission):
    """Allows access to Organization or Admin users."""
    message = "Organization or Admin privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) in (RoleChoices.ADMIN, RoleChoices.ORGANIZER)


class IsCoachOrOrganizerOrAdmin(permissions.BasePermission):
    """Allows access to Coach, Organization, or Admin users."""
    message = "Coach, Organization, or Admin privilege required."

    def has_permission(self, request, view):
        return get_user_role(request.user) in (RoleChoices.ADMIN, RoleChoices.ORGANIZER, RoleChoices.COACH)


class IsTeamManagerOrReadOnly(permissions.BasePermission):
    """Allows read access to all, but creation/update/deletion to Admin, Organizer, or Coach."""
    message = "Admin, Organization, or Coach privilege required."

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return get_user_role(request.user) in (RoleChoices.ADMIN, RoleChoices.ORGANIZER, RoleChoices.COACH)

