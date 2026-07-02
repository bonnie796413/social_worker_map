"""使用案例(application 層)。

一個檔案對應一個業務動作,例如:
- report_danger_point(回報危險點位)
- upload_wayfinding_media(上傳找路媒體)
- list_points_in_bounds(查詢地圖範圍內的點位)

使用案例只協調 domain 與 repository 介面,不碰 Django、HTTP 或 DRF。
"""
