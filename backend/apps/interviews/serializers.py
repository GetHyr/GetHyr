from rest_framework import serializers
from .models import Interview


class InterviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interview
        fields = [
            "id",
            "organization",
            "application",
            "scheduled_start",
            "scheduled_end",
            "platform",
            "meeting_link",
            "rubric",
            "transcript",
            "ai_summary",
            "recommendation",
            "created_by",
            "created_at",
        ]
        read_only_fields = ["organization", "created_by", "created_at", "ai_summary", "recommendation"]