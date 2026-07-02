from django.apps import AppConfig


class DjangoAppConfig(AppConfig):
    """基礎設施層的 Django app:放置 ORM models、repository 實作、加密、儲存等。"""

    default_auto_field = "django.db.models.BigAutoField"
    name = "infrastructure.django_app"
    label = "social_worker"
    verbose_name = "社工危險地圖"
