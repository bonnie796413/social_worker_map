# 社工危險地圖(Social Worker Map)

僅供社工師之間私下分享的危險地圖:標記點位危險指數(1~5 星)與危險類型,並可上傳照片/影片與
找路備註,協助社工安全且順利地抵達個案家。

> 開發規範、架構原則與安全要求請見 [CLAUDE.md](CLAUDE.md)。

## 技術棧

- **前端**:React + TypeScript + Vite(PWA)、Leaflet
- **後端**:Django + GeoDjango + DRF(Python)
- **資料庫**:PostgreSQL + PostGIS
- **執行環境**:後端與資料庫以 Docker 執行;本機 Python 供工具/IDE 使用

## 快速開始

### 後端(Docker)

```bash
cp .env.example .env          # 首次:建立環境變數檔
docker compose up --build     # 啟動 PostGIS + Django
docker compose exec backend python manage.py migrate        # 套用資料庫遷移
docker compose exec backend python manage.py createsuperuser  # 建立管理員
```

- API 健康檢查:http://localhost:8000/api/ping/
- 管理後台:http://localhost:8000/admin/

### 前端

```bash
cd frontend
npm install
npm run dev                   # http://localhost:8081
```

### 本機開發工具(選用)

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
ruff check . && black .
```

> 註:GeoDjango 需要 GDAL/GEOS/PROJ 原生函式庫。本機 venv 適合做工具與 IDE 補全;
> 實際「執行」後端請走 Docker(已內含這些函式庫)。
