"""Repository 抽象介面(domain 層)。

在此用 Protocol 或 ABC 定義持久化的「介面」,例如 DangerPointRepository。
實作放在 infrastructure 層(以 Django ORM 實現),藉此把框架隔離在外層,
讓 domain / application 完全不知道 Django 的存在。
"""
