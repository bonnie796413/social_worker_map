"""危險類型(值物件)。純 Python,無框架相依。"""
from enum import Enum


class DangerType(str, Enum):
    """個案點位可能的危險類型(可複選)。"""

    HARM_OTHERS = "harm_others"               # 傷人
    SELF_HARM = "self_harm"                   # 自殘
    SEXUAL_HARASSMENT = "sexual_harassment"   # 性騷擾
    VERBAL_THREAT = "verbal_threat"           # 言語威脅
    WEAPON = "weapon"                         # 武器
    DANGEROUS_ANIMAL = "dangerous_animal"     # 危險動物(如惡犬)
    SUBSTANCE = "substance"                   # 毒品 / 酒精
    ENVIRONMENT = "environment"               # 環境危險(髒亂、結構不良等)
