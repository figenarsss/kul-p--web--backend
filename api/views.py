# api/views.py dosyasının içi

from rest_framework import viewsets
from .models import Etkinlik
from .serializers import EtkinlikSerializer

# Bütün temel işlemleri (listele, getir, ekle, sil, güncelle)
# bizim için otomatik yapan sihirli bir sınıf
class EtkinlikViewSet(viewsets.ModelViewSet):
    queryset = Etkinlik.objects.all()
    serializer_class = EtkinlikSerializer