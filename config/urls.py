from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from etudiants.views import EtudiantViewSet, CoursViewSet, CustomAuthToken

router = DefaultRouter()
router.register(r'etudiants', EtudiantViewSet)
router.register(r'cours', CoursViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('etudiants.urls')),
    path('api/', include(router.urls)),
    path('api/login/', CustomAuthToken.as_view(), name='api-login'),
]
