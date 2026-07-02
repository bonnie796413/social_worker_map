"""根 URL 設定。"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("presentation.api.urls")),
    path("accounts/", include("allauth.urls")),  # allauth(含 Google SSO)
]
