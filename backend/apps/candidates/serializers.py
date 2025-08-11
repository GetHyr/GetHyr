from rest_framework import serializers
from .models import Candidate, Application


class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = [
            "id",
            "organization",
            "full_name",
            "email",
            "role",
            "location",
            "social_links",
            "work_history",
            "resume_s3_key",
            "source",
            "created_by",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["organization", "created_by", "created_at", "updated_at"]


class ApplicationSerializer(serializers.ModelSerializer):
    candidate = CandidateSerializer(read_only=True)
    candidate_id = serializers.PrimaryKeyRelatedField(queryset=Candidate.objects.all(), write_only=True, source="candidate")

    class Meta:
        model = Application
        fields = [
            "id",
            "organization",
            "job",
            "candidate",
            "candidate_id",
            "stage",
            "fit_score",
            "job_switch_probability",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["organization", "created_at", "updated_at", "fit_score", "job_switch_probability"]