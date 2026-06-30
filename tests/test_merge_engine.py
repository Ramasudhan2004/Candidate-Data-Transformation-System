from src.models.candidate import Candidate
from src.models.skill import Skill

from src.merger.merge_engine import MergeEngine

c1 = Candidate()

c1.full_name = "Barath Kumar"

c1.emails = ["barath@gmail.com"]

c1.skills.append(

    Skill(

        name="Python",

        confidence=95,

        sources=["Resume"]

    )

)

c2 = Candidate()

c2.full_name = "Barath Kumar"

c2.skills.append(

    Skill(

        name="FastAPI",

        confidence=90,

        sources=["LinkedIn"]

    )

)

engine = MergeEngine()

merged = engine.merge_candidates([c1, c2])

for candidate in merged:

    print(candidate)