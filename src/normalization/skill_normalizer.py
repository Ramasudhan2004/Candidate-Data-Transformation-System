from src.normalization.normalizer import Normalizer

from src.constants.skill_mapping import SKILL_MAPPING

from src.models.skill import Skill


class SkillNormalizer(Normalizer):

    def normalize(self, skills):

        normalized = []

        seen = set()

        for skill in skills:

            name = skill.name.lower().strip()

            if name in SKILL_MAPPING:

                standard = SKILL_MAPPING[name]

            else:

                standard = skill.name.title()

            if standard not in seen:

                seen.add(standard)

                normalized.append(

                    Skill(

                        name=standard,

                        confidence=skill.confidence,

                        sources=skill.sources

                    )

                )

        return normalized