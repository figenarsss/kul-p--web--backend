# api/urls.py dosyasının içi

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EtkinlikViewSet

# /etkinlikler, /etkinlikler/1 gibi URL'leri otomatik oluşturan router
router = DefaultRouter()
router.register(r'etkinlikler', EtkinlikViewSet)

urlpatterns = [
    path('', include(router.urls)),
]