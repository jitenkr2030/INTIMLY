from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from accounts.views import RegisterView, MeView
from profiles.views import ProfileViewSet, PreferenceView
from social.views import DiscoveryView, LikeView, PassView, MatchViewSet, ConversationViewSet
from safety.views import BlockView, ReportView, PrivacyView
from billing.views import PlanView, SubscriptionView
router = DefaultRouter()
router.register("profiles", ProfileViewSet, basename="profiles")
router.register("matches", MatchViewSet, basename="matches")
router.register("conversations", ConversationViewSet, basename="conversations")
@api_view(["GET"])
@permission_classes([AllowAny])
def health(request): return Response({"status":"ok","service":"INTIMLY API"})
urlpatterns = [
 path("admin/",admin.site.urls), path("api/v1/health/",health),
 path("api/v1/auth/register/",RegisterView.as_view()), path("api/v1/auth/me/",MeView.as_view()),
 path("api/v1/preferences/",PreferenceView.as_view()), path("api/v1/discovery/feed/",DiscoveryView.as_view()),
 path("api/v1/discovery/like/",LikeView.as_view()), path("api/v1/discovery/pass/",PassView.as_view()),
 path("api/v1/blocks/",BlockView.as_view()), path("api/v1/reports/",ReportView.as_view()),
 path("api/v1/privacy/settings/",PrivacyView.as_view()), path("api/v1/plans/",PlanView.as_view()),
 path("api/v1/subscriptions/",SubscriptionView.as_view()),
 path("api/v1/schema/",SpectacularAPIView.as_view()), path("api/v1/docs/",SpectacularSwaggerView.as_view(url_name="schema")),
 path("api/v1/",include(router.urls)),
]
