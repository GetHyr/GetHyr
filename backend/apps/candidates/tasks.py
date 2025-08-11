from celery import shared_task
from openai import OpenAI
from django.conf import settings
from .models import Application


@shared_task
def task_score_application(application_id: int) -> None:
    app = Application.objects.select_related("job", "candidate").get(id=application_id)
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    prompt = (
        "Given a job description and a candidate profile with work history, "
        "return a JSON with keys: fit_score (0-100 integer) and job_switch_probability (0-100 integer).\n\n"
        f"Job Title: {app.job.title}\nDescription: {app.job.description}\n\n"
        f"Candidate: {app.candidate.full_name}\nRole: {app.candidate.role}\nLocation: {app.candidate.location}\n"
        f"Email: {app.candidate.email}\nWork History: {app.candidate.work_history}\nSkills: {app.job.skills}"
    )
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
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

    app.fit_score = int(data.get("fit_score") or 0)
    app.job_switch_probability = int(data.get("job_switch_probability") or 0)
    app.save(update_fields=["fit_score", "job_switch_probability"])