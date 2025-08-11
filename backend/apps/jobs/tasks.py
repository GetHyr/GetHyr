from celery import shared_task
from django.db import transaction
from openai import OpenAI
from django.conf import settings
from .models import Job


@shared_task
def task_parse_job_description(job_id: int) -> None:
    job = Job.objects.get(id=job_id)
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    prompt = (
        "Parse the following job description into: skills (list), keywords (list),"
        " salary_range (min,max integers) and 8 interview questions (list).\n\n"
        f"Job Title: {job.title}\n\nDescription:\n{job.description}"
    )
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    content = response.choices[0].message.content
    # Simple robust extraction expecting JSON block
    import json
    data = {}
    try:
        start = content.find("{")
        end = content.rfind("}") + 1
        if start != -1 and end != -1:
            data = json.loads(content[start:end])
    except Exception:
        data = {}

    skills = data.get("skills") or []
    keywords = data.get("keywords") or []
    salary = data.get("salary_range") or {}
    questions = data.get("interview_questions") or data.get("questions") or []

    with transaction.atomic():
        job.skills = skills
        job.keywords = keywords
        job.salary_min = salary.get("min")
        job.salary_max = salary.get("max")
        job.interview_questions = questions
        job.save(update_fields=["skills", "keywords", "salary_min", "salary_max", "interview_questions"])