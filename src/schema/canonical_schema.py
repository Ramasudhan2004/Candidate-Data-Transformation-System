from dataclasses import dataclass, field
from typing import List

from src.models.location import Location
from src.models.links import Links
from src.models.skill import Skill
from src.models.education import Education
from src.models.experience import Experience
from src.models.provenance import Provenance


@dataclass
class CanonicalCandidate:

    candidate_id: str = ""

    full_name: str = ""

    emails: List[str] = field(default_factory=list)

    phones: List[str] = field(default_factory=list)

    location: Location = field(default_factory=Location)

    links: Links = field(default_factory=Links)

    headline: str = ""

    years_experience: int = 0

    skills: List[Skill] = field(default_factory=list)

    experience: List[Experience] = field(default_factory=list)

    education: List[Education] = field(default_factory=list)

    provenance: List[Provenance] = field(default_factory=list)

    overall_confidence: int = 0