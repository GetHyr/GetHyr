from __future__ import annotations
from django.db import models
from apps.accounts.models import Organization, User
from apps.jobs.models import Job, PipelineStage


class Candidate(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="candidates")
    full_name = models.CharField(max_length=255)
    email = models.EmailField(blank=True)
    role = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True)
    social_links = models.JSONField(default=dict, blank=True)
    work_history = models.JSONField(default=list, blank=True)
    resume_s3_key = models.CharField(max_length=512, blank=True)
    source = models.CharField(max_length=64, default="manual")
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="created_candidates")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["organization", "email"]),
            models.Index(fields=["organization", "full_name"]),
        ]

    def __str__(self) -> str:
        return self.full_name


class Application(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="applications")
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name="applications")
    stage = models.CharField(max_length=32, choices=PipelineStage.choices, default=PipelineStage.APPLIED)
    fit_score = models.IntegerField(null=True, blank=True)
    job_switch_probability = models.IntegerField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("job", "candidate")
        indexes = [
            models.Index(fields=["organization", "job", "stage"]),
        ]

    def __str__(self) -> str:
        return f"{self.candidate.full_name} -> {self.job.title}"