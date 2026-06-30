from dataclasses import dataclass, field
from typing import List


@dataclass
class Links:
    linkedin: str = ""
    github: str = ""
    portfolio: str = ""
    other: List[str] = field(default_factory=list)