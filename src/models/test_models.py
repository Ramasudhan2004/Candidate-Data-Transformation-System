from src.models.candidate import Candidate
from src.models.skill import Skill

candidate = Candidate()

candidate.candidate_id = "CAND-1001"
candidate.full_name = "Barath Kumar"

candidate.emails.append("barath@gmail.com")
candidate.phones.append("+919876543210")

candidate.location.city = "Chennai"
candidate.location.region = "Tamil Nadu"
candidate.location.country = "IN"

candidate.links.github = "https://github.com/barath"

candidate.skills.append(
    Skill(
        name="Python",
        confidence=95,
        sources=["Resume"]
    )
)

print(candidate)