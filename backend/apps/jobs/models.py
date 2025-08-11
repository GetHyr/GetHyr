from __future__ import annotations
from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.accounts.models import Organization, User


class PipelineStage(models.TextChoices):
    APPLIED = "APPLIED", _("Applied")
    SCREENED = "SCREENED", _("Screened")
    SHORTLISTED = "SHORTLISTED", _("Shortlisted")
    INTERVIEW = "INTERVIEW", _("Interview")
    OFFER = "OFFER", _("Offer")
    HIRED = "HIRED", _("Hired")
    REJECTED = "REJECTED", _("Rejected")


class Job(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="jobs")
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255, blank=True)
    skills = models.JSONField(default=list, blank=True)
    keywords = models.JSONField(default=list, blank=True)
    salary_min = models.IntegerField(null=True, blank=True)
    salary_max = models.IntegerField(null=True, blank=True)
    interview_questions = models.JSONField(default=list, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="created_jobs")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["organization", "title"]),
        ]

    def __str__(self) -> str:
        return f"{self.title} ({self.organization.name})"