from rest_framework import serializers
from .models import Organization, User, OrganizationMembership, Role


class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ["id", "name", "domain", "created_at"]


class OrganizationMembershipSerializer(serializers.ModelSerializer):
    organization = OrganizationSerializer(read_only=True)

    class Meta:
        model = OrganizationMembership
        fields = ["id", "organization", "role", "created_at"]


class UserSerializer(serializers.ModelSerializer):
    memberships = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "current_organization",
            "memberships",
        ]
        read_only_fields = ["memberships"]

    def get_memberships(self, obj):
        memberships = OrganizationMembership.objects.filter(user=obj).select_related("organization")
        return OrganizationMembershipSerializer(memberships, many=True).data


class MembershipCreateSerializer(serializers.Serializer):
    organization_id = serializers.IntegerField()
    role = serializers.ChoiceField(choices=Role.choices)