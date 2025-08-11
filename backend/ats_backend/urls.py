from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from apps.accounts.views import OrganizationViewSet, UserViewSet
from apps.jobs.views import JobViewSet
from apps.candidates.views import CandidateViewSet, ApplicationViewSet, ExtensionIngestView
from apps.outreach.views import OutreachSequenceViewSet, OutreachStatsView, OutreachSendView
from apps.interviews.views import InterviewViewSet

router = routers.DefaultRouter()
router.register(r"organizations", OrganizationViewSet, basename="organization")
router.register(r"users", UserViewSet, basename="user")
router.register(r"jobs", JobViewSet, basename="job")
router.register(r"candidates", CandidateViewSet, basename="candidate")
router.register(r"applications", ApplicationViewSet, basename="application")
router.register(r"outreach/sequences", OutreachSequenceViewSet, basename="outreach-sequence")
router.register(r"interviews", InterviewViewSet, basename="interview")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/outreach/stats", OutreachStatsView.as_view(), name="outreach-stats"),
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/outreach/send", OutreachSendView.as_view(), name="outreach-send"),
    path("api/extension/ingest", ExtensionIngestView.as_view(), name="extension-ingest"),
]