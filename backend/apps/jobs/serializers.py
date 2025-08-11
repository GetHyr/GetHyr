from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            "id",
            "organization",
            "title",
            "description",
            "location",
            "skills",
            "keywords",
            "salary_min",
            "salary_max",
            "interview_questions",
            "created_by",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["organization", "created_by", "created_at", "updated_at", "skills", "keywords", "interview_questions"]