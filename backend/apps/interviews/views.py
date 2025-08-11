from rest_framework import viewsets
from django.db.models import QuerySet
from apps.common.permissions import IsOrgMember, IsAdminOrReadOnly, get_request_organization
from .models import Interview
from .serializers import InterviewSerializer


class InterviewViewSet(viewsets.ModelViewSet):
    serializer_class = InterviewSerializer
    permission_classes = [IsOrgMember & IsAdminOrReadOnly]

    def get_queryset(self) -> QuerySet:
        org = get_request_organization(self.request)
        return Interview.objects.filter(organization=org)

    def perform_create(self, serializer):
        org = get_request_organization(self.request)
        serializer.save(organization=org, created_by=self.request.user)