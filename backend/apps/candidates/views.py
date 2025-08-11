from rest_framework import viewsets
from django.db.models import QuerySet
from apps.common.permissions import IsOrgMember, IsAdminOrReadOnly, get_request_organization
from .models import Candidate, Application
from .serializers import CandidateSerializer, ApplicationSerializer
from .tasks import task_score_application
from rest_framework.views import APIView
from rest_framework import permissions, response, status
from django.conf import settings
from apps.jobs.models import Job


class CandidateViewSet(viewsets.ModelViewSet):
    serializer_class = CandidateSerializer
    permission_classes = [IsOrgMember & IsAdminOrReadOnly]
    filterset_fields = ["email", "role", "location", "source"]
    search_fields = ["full_name", "email", "role", "location"]

    def get_queryset(self) -> QuerySet:
        org = get_request_organization(self.request)
        return Candidate.objects.filter(organization=org)

    def perform_create(self, serializer):
        org = get_request_organization(self.request)
        serializer.save(organization=org, created_by=self.request.user)


class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    permission_classes = [IsOrgMember & IsAdminOrReadOnly]
    filterset_fields = ["job", "stage"]

    def get_queryset(self) -> QuerySet:
        org = get_request_organization(self.request)
        return Application.objects.filter(organization=org).select_related("candidate", "job")

    def perform_create(self, serializer):
        org = get_request_organization(self.request)
        application = serializer.save(organization=org)
        task_score_application.delay(application.id)


class ExtensionIngestView(APIView):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        api_key = request.headers.get("X-Extension-Api-Key")
        if not api_key or api_key != getattr(settings, "EXTENSION_API_KEY", ""):
            return response.Response({"detail": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        org_id = request.data.get("organization_id")
        if not org_id:
            return response.Response({"detail": "organization_id required"}, status=status.HTTP_400_BAD_REQUEST)
        from apps.accounts.models import Organization
        try:
            org = Organization.objects.get(id=org_id)
        except Organization.DoesNotExist:
            return response.Response({"detail": "Organization not found"}, status=status.HTTP_404_NOT_FOUND)

        payload = request.data
        candidate, _ = Candidate.objects.get_or_create(
            organization=org,
            email=payload.get("email") or "",
            defaults={
                "full_name": payload.get("name") or payload.get("full_name") or "",
                "role": payload.get("role") or "",
                "location": payload.get("location") or "",
                "social_links": payload.get("social_links") or {},
                "work_history": payload.get("work_history") or [],
                "source": payload.get("source") or "extension",
            },
        )
        # Auto-match naive: create application to most relevant job by keyword overlap
        jobs = Job.objects.filter(organization=org)
        if jobs.exists():
            best = None
            best_score = -1
            work_text = str(candidate.work_history).lower()
            for job in jobs:
                overlap = sum(1 for k in job.keywords if k.lower() in work_text)
                if overlap > best_score:
                    best = job
                    best_score = overlap
            if best:
                Application.objects.get_or_create(
                    organization=org, job=best, candidate=candidate
                )
        return response.Response({"candidate_id": candidate.id})