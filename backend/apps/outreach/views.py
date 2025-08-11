from rest_framework import viewsets, generics, decorators, response, status
from django.db.models import Count
from apps.common.permissions import IsOrgMember, IsAdminOrReadOnly, get_request_organization
from .models import OutreachSequence, OutreachEmail
from .serializers import OutreachSequenceSerializer, OutreachStatsSerializer
from apps.candidates.models import Candidate
from .tasks import task_send_outreach_email


class OutreachSequenceViewSet(viewsets.ModelViewSet):
    serializer_class = OutreachSequenceSerializer
    permission_classes = [IsOrgMember & IsAdminOrReadOnly]

    def get_queryset(self):
        org = get_request_organization(self.request)
        return OutreachSequence.objects.filter(organization=org)

    def perform_create(self, serializer):
        org = get_request_organization(self.request)
        serializer.save(organization=org, created_by=self.request.user)


class OutreachStatsView(generics.GenericAPIView):
    serializer_class = OutreachStatsSerializer
    permission_classes = [IsOrgMember]

    def get(self, request, *args, **kwargs):
        org = get_request_organization(request)
        qs = OutreachEmail.objects.filter(organization=org)
        counts = qs.values("status").annotate(count=Count("id"))
        stats = {"sent": 0, "opened": 0, "clicked": 0, "replied": 0}
        for row in counts:
            if row["status"] in stats:
                stats[row["status"]] = row["count"]
        return self.response_ok(stats)

    def response_ok(self, data):
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        from rest_framework.response import Response
        return Response(serializer.data)


class OutreachSendView(generics.GenericAPIView):
    permission_classes = [IsOrgMember]

    @decorators.permission_classes([IsOrgMember])
    def post(self, request):
        org = get_request_organization(request)
        sequence_id = request.data.get("sequence_id")
        candidate_ids = request.data.get("candidate_ids", [])
        if not sequence_id or not candidate_ids:
            return response.Response({"detail": "sequence_id and candidate_ids required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            sequence = OutreachSequence.objects.get(id=sequence_id, organization=org)
        except OutreachSequence.DoesNotExist:
            return response.Response({"detail": "Sequence not found"}, status=status.HTTP_404_NOT_FOUND)
        candidates = Candidate.objects.filter(id__in=candidate_ids, organization=org)
        created = []
        for cand in candidates:
            email = OutreachEmail.objects.create(
                organization=org,
                candidate=cand,
                sequence=sequence,
                subject="",
                body="",
                metadata={"steps": sequence.steps},
            )
            task_send_outreach_email.delay(email.id)
            created.append(email.id)
        return response.Response({"scheduled": created})