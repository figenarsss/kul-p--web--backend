# api/models.py dosyasının içi

from django.db import models

# Etkinliklerimizi saklayacağımız veritabanı tablosunun planı
class Etkinlik(models.Model):
    baslik = models.CharField(max_length=200)
    aciklama = models.TextField()
    tarih = models.DateTimeField()
    konum = models.CharField(max_length=200)

    # Bu fonksiyon, yönetim panelinde her kaydın başlığıyla görünmesini sağlar
    def _str_(self):
        return self.baslik