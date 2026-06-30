from dataclasses import dataclass, field
from typing import List


@dataclass
class Skill:
    name: str = ""
    confidence: int = 0
    sources: List[str] = field(default_factory=list)