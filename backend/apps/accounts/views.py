from rest_framework import viewsets, permissions, decorators, response, status
from django.db.models import QuerySet
from .models import Organization, User, OrganizationMembership, Role
from .serializers import OrganizationSerializer, UserSerializer, MembershipCreateSerializer
from apps.common.permissions import IsSuperAdmin, IsOrgMember, get_request_organization


class OrganizationViewSet(viewsets.ModelViewSet):
    serializer_class = OrganizationSerializer
    permission_classes = [IsSuperAdmin]
    queryset = Organization.objects.all()


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self) -> QuerySet:
        org = get_request_organization(self.request)
        if org:
            return User.objects.filter(organizations=org).distinct()
        return User.objects.none()

    @decorators.action(detail=True, methods=["post"], url_path="memberships")
    def add_membership(self, request, pk=None):
        serializer = MembershipCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        org_id = serializer.validated_data["organization_id"]
        role = serializer.validated_data["role"]
        user = self.get_object()
        org = Organization.objects.get(id=org_id)
        if not OrganizationMembership.objects.filter(user=request.user, organization=org, role__in=[Role.SUPER_ADMIN, Role.ORG_ADMIN]).exists():
            return response.Response({"detail": "Forbidden"}, status=status.HTTP_403_FORBIDDEN)
        OrganizationMembership.objects.update_or_create(user=user, organization=org, defaults={"role": role})
        return response.Response(UserSerializer(user).data)