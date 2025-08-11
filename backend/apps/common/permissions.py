from rest_framework.permissions import BasePermission, SAFE_METHODS
from apps.accounts.models import Organization, OrganizationMembership, Role, User


class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        user: User = request.user
        if not user.is_authenticated:
            return False
        return OrganizationMembership.objects.filter(user=user, role=Role.SUPER_ADMIN).exists()


class IsOrgMember(BasePermission):
    def has_permission(self, request, view):
        user: User = request.user
        if not user.is_authenticated:
            return False
        org = get_request_organization(request)
        if org is None:
            return False
        return OrganizationMembership.objects.filter(user=user, organization=org).exists()


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        user: User = request.user
        if not user.is_authenticated:
            return False
        org = get_request_organization(request)
        if org is None:
            return False
        return OrganizationMembership.objects.filter(
            user=user, organization=org, role__in=[Role.SUPER_ADMIN, Role.ORG_ADMIN]
        ).exists()


def get_request_organization(request) -> Organization | None:
    user: User = request.user
    if not user.is_authenticated:
        return None
    org_id = request.headers.get("X-Org-Id") or request.query_params.get("org_id") or getattr(user, "current_organization_id", None)
    if org_id:
        try:
            return Organization.objects.get(id=org_id)
        except Organization.DoesNotExist:
            return None
    return None