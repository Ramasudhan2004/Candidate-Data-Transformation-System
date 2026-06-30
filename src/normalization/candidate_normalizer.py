from src.normalization.name_normalizer import NameNormalizer
from src.normalization.email_normalizer import EmailNormalizer
from src.normalization.phone_normalizer import PhoneNormalizer
from src.normalization.location_normalizer import LocationNormalizer
from src.normalization.skill_normalizer import SkillNormalizer
from src.normalization.experience_normalizer import ExperienceNormalizer


class CandidateNormalizer:

    def __init__(self):

        self.name_normalizer = NameNormalizer()

        self.email_normalizer = EmailNormalizer()

        self.phone_normalizer = PhoneNormalizer()

        self.location_normalizer = LocationNormalizer()

        self.skill_normalizer = SkillNormalizer()

        self.experience_normalizer = ExperienceNormalizer()

    def normalize(self, candidate):

        candidate.full_name = self.name_normalizer.normalize(
            candidate.full_name
        )

        candidate.emails = self.email_normalizer.normalize(
            candidate.emails
        )

        candidate.phones = self.phone_normalizer.normalize(
            candidate.phones
        )

        candidate.location = self.location_normalizer.normalize(
            candidate.location
        )

        candidate.skills = self.skill_normalizer.normalize(
            candidate.skills
        )

        candidate.experience = self.experience_normalizer.normalize(
            candidate.experience
        )

        return candidate