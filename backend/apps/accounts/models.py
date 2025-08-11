from __future__ import annotations
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _


class Organization(models.Model):
    name = models.CharField(max_length=255, unique=True)
    domain = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class Role(models.TextChoices):
    SUPER_ADMIN = "SUPER_ADMIN", _("Super Admin")
    ORG_ADMIN = "ORG_ADMIN", _("Org Admin")
    RECRUITER = "RECRUITER", _("Recruiter")
    HIRING_MANAGER = "HIRING_MANAGER", _("Hiring Manager")


class User(AbstractUser):
    # username, email, first_name, last_name from AbstractUser
    organizations = models.ManyToManyField(
        Organization,
        through="OrganizationMembership",
        related_name="users",
        blank=True,
    )
    current_organization = models.ForeignKey(
        Organization, null=True, blank=True, on_delete=models.SET_NULL, related_name="current_users"
    )

    def has_org_role(self, organization: Organization, roles: list[str] | tuple[str, ...]) -> bool:
        return OrganizationMembership.objects.filter(user=self, organization=organization, role__in=roles).exists()


class OrganizationMembership(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    role = models.CharField(max_length=32, choices=Role.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "organization")

    def __str__(self) -> str:
        return f"{self.user.username} in {self.organization.name} as {self.role}"