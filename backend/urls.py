# backend/urls.py dosyasının içi

from django.contrib import admin
from django.urls import path, include # 'include' fonksiyonunu ekliyoruz

urlpatterns = [
    path('admin/', admin.site.urls),
    # /api/ ile başlayan tüm istekleri, api uygulamamızın urls.py dosyasına yönlendir
    path('api/', include('api.urls')),
]