"""ORM models(基礎設施層)。

實作要點:
- 在此定義 Django ORM models(含 GeoDjango 的 PointField),並透過 repository
  對應到 domain 實體。
- 模型保持「瘦」:只負責資料映射與持久化,商業邏輯放在 domain / application 層。
- 危險點位的空間欄位請用 `django.contrib.gis.db.models.PointField`。
"""
