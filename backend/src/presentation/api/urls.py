"""API 路由。"""
from django.urls import path

from presentation.api.views import PingView

app_name = "api"

urlpatterns = [
    path("ping/", PingView.as_view(), name="ping"),
]
