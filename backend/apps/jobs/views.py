from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db.models import QuerySet

from apps.common.permissions import IsOrgMember, IsAdminOrReadOnly, get_request_organization
from .models import Job
from .serializers import JobSerializer
from .tasks import task_parse_job_description


class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer
    permission_classes = [IsOrgMember & IsAdminOrReadOnly]
    filterset_fields = ["title", "location"]
    search_fields = ["title", "description"]
    ordering = ["-created_at"]

    def get_queryset(self) -> QuerySet:
        org = get_request_organization(self.request)
        return Job.objects.filter(organization=org)

    def perform_create(self, serializer):
        org = get_request_organization(self.request)
        job = serializer.save(organization=org, created_by=self.request.user)
        task_parse_job_description.delay(job.id)

    @action(detail=False, methods=["get"], url_path="list")
    def list_alias(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)