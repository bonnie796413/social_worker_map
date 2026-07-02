# 社工危險地圖 — 後端容器
# 採 Debian 系映像,方便用 apt 安裝 GeoDjango 需要的原生函式庫(GDAL/GEOS/PROJ)
FROM python:3.12-slim

# GeoDjango 依賴的原生函式庫;binutils 讓 ctypes 找得到這些 .so 檔
RUN apt-get update && apt-get install -y --no-install-recommends \
        binutils \
        libproj-dev \
        gdal-bin \
        libgeos-dev \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app/src

WORKDIR /app

# 先安裝相依套件,善用 Docker layer 快取
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 複製專案原始碼
COPY . .

EXPOSE 8000

# 預設啟動開發伺服器(正式環境改用 gunicorn,見 CLAUDE.md)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
