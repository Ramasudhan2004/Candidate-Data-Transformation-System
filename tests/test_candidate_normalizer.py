from src.models.candidate import Candidate
from src.models.skill import Skill

from src.normalization.candidate_normalizer import CandidateNormalizer


candidate = Candidate()

candidate.full_name = "BARATH kumar"

candidate.emails = [

    "BARATH@gmail.com",

    " barath@gmail.com "

]

candidate.phones = [

    "9876543210",

    "+91 98765 43210"

]

candidate.location.city = "chennai"

candidate.location.region = "tamil nadu"

candidate.location.country = "india"

candidate.skills.append(

    Skill(

        name="python programming",

        confidence=95,

        sources=["Resume"]

    )

)

normalizer = CandidateNormalizer()

candidate = normalizer.normalize(candidate)

print(candidate)