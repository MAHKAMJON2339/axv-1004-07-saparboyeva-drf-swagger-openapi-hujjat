# Loyiha: DRF OpenAPI/Swagger Hujjatlashtirish va Pytest Testlar
# Muallif: Saparboyeva Dilnura Maqsud qizi (1004-guruh, 10-sinf)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, RegisterView

router = DefaultRouter()
router.register(r"courses", CourseViewSet, basename="courses")

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="api-register"),
    path("", include(router.urls)),
]
