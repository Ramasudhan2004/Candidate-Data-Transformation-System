from src.models.candidate import Candidate
from src.models.skill import Skill
from src.models.experience import Experience

from src.validation.candidate_validator import CandidateValidator


candidate = Candidate()

candidate.candidate_id = "C001"

candidate.full_name = "Barath Kumar"

candidate.emails.append("barath@gmail.com")

candidate.phones.append("+91943210")

candidate.location.country = "India"

candidate.years_experience = 3

candidate.skills.append(
    Skill(
        name="Python",
        confidence=95,
        sources=["Resume"]
    )
)

candidate.experience.append(

    Experience(

        company="ABC Technologies",

        title="Python Developer",

        start_date="Jan 2022",

        end_date="Present",

        summary="Backend Development"
    )
)

validator = CandidateValidator()

result = validator.validate(candidate)

print(result)