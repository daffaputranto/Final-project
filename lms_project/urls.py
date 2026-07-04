from django.contrib import admin
from django.urls import path
from core.api import api  # Pastikan 'api' di sini mengarah ke 'api' yang sama dengan di api.py

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', api.urls), # Ini pintu utama untuk semua endpoint kita
]