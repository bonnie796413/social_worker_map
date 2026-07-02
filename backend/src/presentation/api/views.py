"""API views(呈現層)。

views 只負責:接收請求 → 呼叫 application 層的 use case → 回傳結果。
不要在這裡寫商業邏輯。
"""
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView


class PingView(APIView):
    """健康檢查端點,用於確認後端正常運作。"""

    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"status": "ok", "service": "social-worker-map-api"})
