from __future__ import annotations
from django.db import models
from apps.accounts.models import Organization, User
from apps.candidates.models import Candidate


class OutreachSequence(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="outreach_sequences")
    name = models.CharField(max_length=255)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    steps = models.JSONField(default=list)  # list of {day_offset, subject_template, body_template}
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class OutreachEmail(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    sequence = models.ForeignKey(OutreachSequence, on_delete=models.SET_NULL, null=True)
    subject = models.CharField(max_length=255)
    body = models.TextField()
    sent_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=32, default="pending")  # pending/sent/opened/clicked/replied/bounced
    metadata = models.JSONField(default=dict, blank=True)


class OutreachEvent(models.Model):
    email = models.ForeignKey(OutreachEmail, on_delete=models.CASCADE, related_name="events")
    event_type = models.CharField(max_length=32)  # open/click/reply/bounce
    occurred_at = models.DateTimeField(auto_now_add=True)
    data = models.JSONField(default=dict, blank=True)