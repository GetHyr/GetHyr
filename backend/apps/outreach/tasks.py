from celery import shared_task
from django.utils import timezone
from openai import OpenAI
from django.conf import settings
from .models import OutreachEmail, OutreachSequence
from apps.candidates.models import Candidate


def personalize_email(subject_template: str, body_template: str, candidate: Candidate, job_title: str | None) -> tuple[str, str]:
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    prompt = (
        "Personalize the following email subject and body for a recruiting outreach. "
        "Return JSON with keys subject and body.\n\n"
        f"Subject template: {subject_template}\nBody template: {body_template}\n"
        f"Candidate: {candidate.full_name}, role={candidate.role}, location={candidate.location}\n"
        f"Job title: {job_title or ''}"
    )
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
    )
    content = response.choices[0].message.content
    import json
    data = {}
    try:
        start = content.find("{")
        end = content.rfind("}") + 1
        if start != -1 and end != -1:
            data = json.loads(content[start:end])
    except Exception:
        data = {}

    return data.get("subject") or subject_template, data.get("body") or body_template


@shared_task
def task_send_outreach_email(outreach_email_id: int) -> None:
    email = OutreachEmail.objects.select_related("candidate", "sequence").get(id=outreach_email_id)
    subject, body = personalize_email(
        email.metadata.get("subject_template", email.subject),
        email.metadata.get("body_template", email.body),
        email.candidate,
        email.metadata.get("job_title"),
    )
    # Here you would integrate with an email provider (SES, SendGrid, etc.)
    # For now, mark as sent and store personalized content
    email.subject = subject
    email.body = body
    email.sent_at = timezone.now()
    email.status = "sent"
    email.save(update_fields=["subject", "body", "sent_at", "status"])