"""開發環境設定。"""
from .base import *  # noqa: F401,F403

DEBUG = True
ALLOWED_HOSTS = ["*"]

# 開發方便:允許所有 CORS 來源(正式環境請改用白名單)
CORS_ALLOW_ALL_ORIGINS = True
