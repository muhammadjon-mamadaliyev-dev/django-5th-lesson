from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    TestViewSet,
    SavolYaratishAPIView,
    TestYuborishAPIView,
    NatijalarAPIView
)

router = DefaultRouter()
router.register("testlar", TestViewSet)

urlpatterns = [
    path("auth/kirish/", TokenObtainPairView.as_view()),
    path("auth/yangilash/", TokenRefreshView.as_view()),
    path("api/", include(router.urls)),
    path("api/test/<int:test_id>/savol-qoshish/", SavolYaratishAPIView.as_view()),
    path("api/test/<int:test_id>/yuborish/", TestYuborishAPIView.as_view()),
    path("api/natijalar/", NatijalarAPIView.as_view()),
]