# api/serializers.py dosyasının içi

from rest_framework import serializers
from .models import Etkinlik

# Etkinlik verilerini JSON formatına çevirecek tercüman sınıfı
class EtkinlikSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etkinlik
        # JSON'da hangi alanların gösterileceğini belirtiyoruz
        fields = ['id', 'baslik', 'aciklama', 'tarih','konum']