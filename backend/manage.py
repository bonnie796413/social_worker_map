#!/usr/bin/env python
"""Django 命令列工具入口。"""
import os
import sys
from pathlib import Path


def main() -> None:
    # 將 src 加入匯入路徑,讓 config / domain / application 等以頂層套件匯入
    src_dir = Path(__file__).resolve().parent / "src"
    sys.path.insert(0, str(src_dir))

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:  # pragma: no cover
        raise ImportError(
            "找不到 Django,請先安裝相依套件,或於 Docker 容器內執行。"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
