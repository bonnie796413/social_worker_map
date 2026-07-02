# CLAUDE.md — 社工危險地圖(Social Worker Map)

> 這份文件是本專案的「開發憲法」。專案目前為**全新空專案**,尚無程式碼,因此本文件記錄的是
> **既定的規劃與技術決策**,作為每一次開發的依據。動手前請先讀完「架構原則」與「安全與個資」兩節。

---

## 1. 專案概述

一個**僅供社工師之間私下分享**的危險地圖,核心目的是保護社工的人身安全與提升家訪效率。

兩大核心功能:

1. **危險指數分享** — 在地圖上對特定點位標記 **1~5 顆星**的危險指數,並標註**危險類型**
   (傷人、自殘、性騷擾……),讓即將前往的社工事先知道風險。
2. **找路資訊** — 有些個案的家很難找,因此可上傳**照片/影片**並加上**文字備註**(怎麼走、地標、
   門牌特徵等),讓社工看地圖就知道如何抵達個案家。

> ⚠️ 這是**封閉式、高敏感**的系統。資料一旦外流,後果比一般個資外洩更嚴重(涉及具名指認、名譽
> 風險)。所有設計都必須以「最小存取、可追溯、加密保存」為前提。

---

## 2. 領域名詞(Glossary)

| 名詞 | 英文 / 程式命名 | 說明 |
|---|---|---|
| 危險點位 | `danger_point` | 地圖上的一個地理座標,代表一個需要注意的地點 |
| 危險指數 | `danger_rating` | 1~5 的整數(顆星),數字越高越危險 |
| 危險類型 | `danger_type` | 危險的種類,可複選。例:傷人、自殘、性騷擾、言語威脅、武器、危險動物、毒品/酒精、環境危險 |
| 危險回報 | `danger_report` | 某位社工對某點位的一筆回報(含指數、類型、備註、回報人、時間)。一個點位可累積多筆回報 |
| 找路資訊 | `wayfinding_info` | 抵達個案家的引導資訊(文字備註 + 媒體) |
| 媒體 | `media_asset` | 上傳的照片或影片;**檔案本體存物件儲存,資料庫只存中繼資料** |
| 個案 | `case` | 服務對象。**最高敏感等級**,姓名/電話等個資必須加密 |
| 社工 | `social_worker` | 系統使用者,需經身分審核才能使用 |
| 稽核紀錄 | `audit_log` | 誰在何時對什麼資料做了什麼操作 |

---

## 3. 技術棧

| 層 | 技術 |
|---|---|
| 前端 | **React + TypeScript + Vite**,打包為 **PWA**(現場手機優先)。地圖用 **Leaflet / react-leaflet** + OpenStreetMap;導航交給外部 Google Maps app(以連結跳轉,不嵌入) |
| 後端 | **Django + GeoDjango + Django REST Framework (DRF)**,Python |
| 資料庫 | **PostgreSQL + PostGIS**(空間查詢引擎) |
| 媒體儲存 | 物件儲存:**Cloudflare R2** 或自架 **MinIO**(S3 相容);**嚴禁把檔案塞進資料庫** |
| 加密 | 欄位級 **AES-256**(姓名/電話/個資),金鑰由密鑰管理服務或環境變數提供 |
| 身分驗證 | **Google SSO(OAuth2 / OIDC)** 登入 + 邀請制 + 管理員審核 + 角色權限(RBAC)。SPA + DRF 建議用 `django-allauth`(+ `dj-rest-auth`) |

---

## 4. 架構原則:在 Django 上維持乾淨架構

本專案採**乾淨架構(Clean Architecture)**。Django 預設鼓勵「胖 model」寫法,會與乾淨架構衝突,
因此以下規範**必須遵守**,避免大家退回 Django 預設寫法:

**分層(由內而外,依賴方向只能向內):**

1. **domain(領域層)** — 純 Python,**不可 import Django**。放實體(entities)、值物件
   (value objects)、以及 repository 的**抽象介面**(用 `Protocol` 或 `ABC`)。商業規則放這裡。
2. **application(應用層)** — 使用案例(use cases)/ 服務(services)。協調 domain 與 repository,
   一個使用案例對應一個業務動作(例:`回報危險點位`、`上傳找路媒體`、`查詢範圍內點位`)。
3. **infrastructure(基礎設施層)** — Django 的實作細節:ORM models(含 GeoDjango)、repository
   的**實作**、物件儲存、加密、外部服務。**Django ORM 只能出現在這一層**。
4. **presentation(呈現層)** — DRF 的 views / serializers / urls,以及前端 React。

**鐵則:**

- **Django ORM model 不可外洩到 domain / application 層。** 透過 repository 介面隔離,讓 domain
  完全不知道 Django 的存在。
- **Django model 保持「瘦」** — 只負責資料映射與持久化,不放商業邏輯。商業邏輯一律在 domain /
  use case。
- **不要在 view / serializer 裡寫商業邏輯**,view 只負責收參數 → 呼叫 use case → 回傳結果。
- 加密欄位的查詢限制見第 7 節。

---

## 5. 目錄結構(規劃)

```
social_worker_map/
├─ docker-compose.yml            # PostGIS + 後端容器(開發用)
├─ .env / .env.example           # 環境變數(.env 不進版控)
├─ CLAUDE.md / README.md
├─ backend/
│  ├─ Dockerfile                 # 含 GDAL/GEOS/PROJ 的後端映像
│  ├─ requirements.txt
│  ├─ pyproject.toml             # ruff / black 設定
│  ├─ manage.py
│  └─ src/
│     ├─ config/                 # Django 框架膠水層(進入點)
│     │  ├─ settings/            # base / dev / prod 分檔
│     │  └─ urls.py · wsgi.py · asgi.py
│     ├─ domain/                 # 純 Python,無 Django 依賴
│     │  ├─ entities/            # danger_point, danger_report, case, media_asset...
│     │  ├─ value_objects/       # danger_rating, danger_type...
│     │  └─ repositories/        # 抽象介面(Protocol/ABC)
│     ├─ application/
│     │  ├─ use_cases/           # 一個檔案一個使用案例
│     │  └─ dtos/
│     ├─ infrastructure/
│     │  └─ django_app/          # Django app(label = social_worker)
│     │     ├─ models/           # Django ORM models(含 GeoDjango PointField)
│     │     ├─ repositories/     # 實作 domain 的 repository 介面
│     │     ├─ encryption/       # 欄位級加密
│     │     ├─ storage/          # 物件儲存(R2 / MinIO)
│     │     └─ migrations/
│     └─ presentation/
│        └─ api/                 # DRF views / serializers / urls(/api/ping/)
└─ frontend/                     # Vite + React + TS + PWA
   └─ src/
      ├─ features/               # 依功能切:map / report / wayfinding / auth
      ├─ components/             # 共用 UI 元件
      ├─ services/               # 後端 API 串接(api.ts)
      ├─ hooks/
      └─ types/
```

---

## 6. 程式碼慣例

- **前端命名:`camelCase`**(變數、函式);元件用 `PascalCase`;型別/介面用 `PascalCase`。
- **後端命名:`snake_case`**(變數、函式、模組);類別用 `PascalCase`(Python 慣例)。
- **註解一律使用繁體中文。**
- **型別**:Python 全面使用 type hints;前端使用 TypeScript,避免 `any`。
- **格式化 / Lint**(專案建立後啟用):
  - 後端:`ruff`(lint)+ `black`(格式化)。
  - 前端:`eslint` + `prettier`。
- 提交前確保 lint 與測試通過。

---

## 7. 安全與個資(最高優先)⚠️

這是本專案最重要的一節。違反以下任一條都視為嚴重缺陷:

**加密**
- **姓名、電話、以及任何個案個資,儲存時必須以 AES-256 欄位級加密。** 實作為 infrastructure 層的
  自訂 Django model field 或 value converter,domain 層只看到明文。
- 建議使用經審查的函式庫(如 `cryptography`),採**認證式加密(AES-GCM)**。
- **加密金鑰嚴禁進入程式碼或版控。** 開發環境用環境變數,正式環境用密鑰管理服務 / Vault / 雲端
  KMS。需有金鑰輪替計畫。
- **查詢限制**:加密欄位無法用 SQL 直接搜尋/篩選。設計時避免以姓名/電話查詢;若必須做等值比對,
  另建 HMAC 盲索引(blind index),不要為了查詢而降級成可逆明文。

**存取控制**
- 全系統**封閉**:支援 **Google SSO** 登入,但 **SSO 只負責「驗證身分」,不等於「取得授權」**
  ——首次以 Google 登入後,仍須在邀請名單內 / 經管理員審核,才能存取任何危險資料。
- 可限制允許登入的 Google 網域或帳號(allowlist),降低任意帳號註冊的風險。
- 採 **RBAC**(角色權限):一般社工 / 管理員 等。
- 未通過審核者不得讀取任何危險資料。

**稽核與紀錄**
- 對敏感資料的讀取與異動都要寫 **audit_log**(誰、何時、對什麼、做了什麼)。
- **日誌、錯誤回報(如 Sentry)中嚴禁出現個資**;上報前先遮蔽(scrub)。

**傳輸與儲存**
- 全程 HTTPS/TLS;資料庫啟用 at-rest 加密作為縱深防禦。
- 物件儲存的媒體採私有存取,以**短效簽章 URL** 提供,不可公開。

**法律與倫理設計**
- 資料定位為**「主觀的安全提醒」而非事實指控**,UI 文案與資料模型都應反映此立場。
- 設定**資料保存期限**與刪除機制;提供更正/移除流程。
- 遵循台灣《個人資料保護法》之蒐集、處理、利用原則。

---

## 8. 資料模型重點(規劃)

> 實作時請先在 domain 層定義實體,再於 infrastructure 層對應 Django model。

- **`social_worker`**:登入帳號;`name`、`phone`、社工證號 → **加密**;`is_approved`、`role`。
- **`danger_point`**:`location`(GeoDjango `PointField`)、`address`(可選)、彙總後的
  `danger_rating`、建立/更新時間。
- **`danger_report`**:隸屬某 `danger_point`;`danger_rating`(1~5)、`danger_types`(可複選)、
  `note`、`reported_by`、時間。一個點位可有多筆回報。
- **`wayfinding_info`**:隸屬某 `danger_point`;`note`(找路說明)+ 關聯多個 `media_asset`。
- **`media_asset`**:`type`(photo/video)、`storage_key`、`thumbnail`、`uploaded_by`、時間。
  **檔案本體在物件儲存,DB 只存中繼資料。**
- **`case`**(個案,可選且最敏感):`name`、`phone` → **加密**。
- **`audit_log`**:`actor`、`action`、`target`、`timestamp`。

空間查詢(找視窗範圍內 / 附近的點位)一律用 PostGIS,經由 GeoDjango / repository 進行。

---

## 9. 常用指令

開發環境:**後端與 PostGIS 以 Docker 執行**;**前端以本機 Node 執行**;本機 Python venv 供工具/IDE 使用。
(Python 3.12 已透過 winget 安裝;GeoDjango 的 GDAL/GEOS/PROJ 由 Docker 容器提供。)

```bash
# === 後端(Docker)===
docker compose up -d --build                                  # 啟動 PostGIS + Django(首次會建置映像)
docker compose exec backend python manage.py migrate         # 套用資料庫遷移
docker compose exec backend python manage.py makemigrations  # 產生遷移
docker compose exec backend python manage.py createsuperuser # 建立管理員
docker compose exec backend python manage.py test            # 執行測試
docker compose logs -f backend                               # 追蹤後端日誌
docker compose down                                          # 停止

# 健康檢查 http://localhost:8000/api/ping/   後台 http://localhost:8000/admin/
# 資料庫對外埠為 5433(容器內部仍為 5432)

# === 前端(本機)===
cd frontend
npm install            # 首次
npm run dev            # 開發伺服器 http://localhost:8081
npm run build          # 打包(含 tsc 型別檢查)
npm run lint           # lint

# === 後端工具(本機 venv,選用)===
cd backend
.venv\Scripts\activate     # Windows
ruff check . && black .    # lint + 格式化
```

---

## 10. 切記不要做(Gotchas)

- ❌ 不要把媒體檔案存進資料庫——一律走物件儲存。
- ❌ 不要把加密金鑰、API key、密碼寫進程式碼或版控。
- ❌ 不要在日誌或錯誤回報中印出姓名、電話等個資。
- ❌ 不要在 domain / application 層 import Django 或直接用 ORM。
- ❌ 不要在 view / serializer 裡寫商業邏輯。
- ❌ 不要讓未審核的使用者讀到任何危險資料。
