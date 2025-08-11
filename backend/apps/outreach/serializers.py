from rest_framework import serializers
from .models import OutreachSequence, OutreachEmail, OutreachEvent


class OutreachSequenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutreachSequence
        fields = ["id", "organization", "name", "steps", "created_by", "created_at"]
        read_only_fields = ["organization", "created_by", "created_at"]


class OutreachStatsSerializer(serializers.Serializer):
    sent = serializers.IntegerField()
    opened = serializers.IntegerField()
    clicked = serializers.IntegerField()
    replied = serializers.IntegerField()