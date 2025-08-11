from __future__ import annotations
from django.db import models
from apps.accounts.models import Organization, User
from apps.candidates.models import Application


class Interview(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="interviews")
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name="interviews")
    scheduled_start = models.DateTimeField()
    scheduled_end = models.DateTimeField()
    platform = models.CharField(max_length=64, blank=True)  # Google/Outlook/Zoom
    meeting_link = models.URLField(blank=True)
    rubric = models.JSONField(default=dict, blank=True)
    transcript = models.TextField(blank=True)
    ai_summary = models.TextField(blank=True)
    recommendation = models.CharField(max_length=16, blank=True)  # hire/no-hire
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)