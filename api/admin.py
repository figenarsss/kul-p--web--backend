# api/admin.py dosyasının içi

from django.contrib import admin
from .models import Etkinlik # Kendi Etkinlik modelimizi içeri alıyoruz

# Etkinlik modelini yönetim paneline kaydet
admin.site.register(Etkinlik)