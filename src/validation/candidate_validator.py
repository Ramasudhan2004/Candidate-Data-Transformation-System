from src.validation.email_validator import EmailValidator
from src.validation.phone_validator import PhoneValidator
from src.validation.skill_validator import SkillValidator
from src.validation.experience_validator import ExperienceValidator


class CandidateValidator:

    def __init__(self):

        self.email_validator = EmailValidator()
        self.phone_validator = PhoneValidator()
        self.skill_validator = SkillValidator()
        self.experience_validator = ExperienceValidator()

    def validate(self, candidate):

        errors = []

        # --------------------
        # Candidate ID
        # --------------------

        if not candidate.candidate_id:
            errors.append("Candidate ID is missing.")

        # --------------------
        # Name
        # --------------------

        if not candidate.full_name.strip():
            errors.append("Candidate name is missing.")

        # --------------------
        # Emails
        # --------------------

        for email in candidate.emails:

            if not self.email_validator.validate(email):

                errors.append(f"Invalid email: {email}")

        # --------------------
        # Phones
        # --------------------

        for phone in candidate.phones:

            if not self.phone_validator.validate(phone):

                errors.append(f"Invalid phone: {phone}")

        # --------------------
        # Skills
        # --------------------

        for skill in candidate.skills:

            if not self.skill_validator.validate(skill.name):

                errors.append(f"Unknown skill: {skill.name}")

        # --------------------
        # Experience
        # --------------------

        for exp in candidate.experience:

            if not self.experience_validator.validate(exp):

                errors.append(
                    f"Invalid experience record: {exp.company}"
                )

        # --------------------
        # Years of Experience
        # --------------------

        if candidate.years_experience < 0:

            errors.append(
                "Years of experience cannot be negative."
            )

        # --------------------
        # Location
        # --------------------

        if candidate.location.country == "":

            errors.append(
                "Country is missing."
            )

        # --------------------
        # Final Result
        # --------------------

        return {

            "is_valid": len(errors) == 0,

            "errors": errors

        }