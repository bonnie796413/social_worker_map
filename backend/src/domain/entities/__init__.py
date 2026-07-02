"""領域實體(entities)。純 Python,無框架相依。

實作要點:在此定義具身分的核心物件,例如:
- DangerPoint(危險點位)
- DangerReport(危險回報)
- WayfindingInfo(找路資訊)
- MediaAsset(媒體中繼資料)
- Case(個案;最高敏感,姓名/電話屬加密欄位)

實體只表達商業概念與規則,不可依賴 Django 或資料庫。
"""
