import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from apps.accounts.models import User, Organization, OrganizationMembership, Role

@pytest.mark.django_db
def test_job_creation_requires_org_header(monkeypatch):
    user = User.objects.create_user(username='u1', password='p')
    org = Organization.objects.create(name='Org')
    OrganizationMembership.objects.create(user=user, organization=org, role=Role.ORG_ADMIN)
    client = APIClient()
    client.force_authenticate(user)
    # missing header
    resp = client.post('/api/jobs/', { 'title': 'T', 'description': 'D' }, format='json')
    assert resp.status_code in (403, 401)

@pytest.mark.django_db
def test_job_creation_with_org_header(monkeypatch):
    called = { 'v': False }
    def fake_delay(job_id):
        called['v'] = True
    from apps.jobs import tasks
    monkeypatch.setattr(tasks.task_parse_job_description, 'delay', fake_delay)

    user = User.objects.create_user(username='u1', password='p')
    org = Organization.objects.create(name='Org')
    OrganizationMembership.objects.create(user=user, organization=org, role=Role.ORG_ADMIN)
    client = APIClient()
    client.force_authenticate(user)
    resp = client.post('/api/jobs/', { 'title': 'T', 'description': 'D' }, format='json', HTTP_X_ORG_ID=str(org.id))
    assert resp.status_code == 201
    assert called['v'] is True