import pytest
from rest_framework.test import APIClient
from django.conf import settings
from apps.accounts.models import Organization

@pytest.mark.django_db
def test_ingest_requires_api_key(settings):
    settings.EXTENSION_API_KEY = 'k'
    client = APIClient()
    org = Organization.objects.create(name='O')
    r = client.post('/api/extension/ingest', { 'organization_id': org.id, 'name': 'A' }, format='json')
    assert r.status_code == 401
    r2 = client.post('/api/extension/ingest', { 'organization_id': org.id, 'name': 'A' }, format='json', HTTP_X_EXTENSION_API_KEY='k')
    assert r2.status_code == 200