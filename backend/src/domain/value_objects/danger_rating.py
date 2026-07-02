"""危險指數(值物件)。純 Python,無框架相依。"""
from dataclasses import dataclass


@dataclass(frozen=True)
class DangerRating:
    """1~5 顆星的危險指數;數字越大越危險。"""

    value: int

    def __post_init__(self) -> None:
        if not 1 <= self.value <= 5:
            raise ValueError("危險指數必須介於 1 到 5 之間")
