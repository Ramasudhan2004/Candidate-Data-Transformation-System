from src.validation.validator import Validator
from src.constants.skills import KNOWN_SKILLS


class SkillValidator(Validator):

    def validate(self, skill: str):

        if not skill:
            return False

        return skill.strip() in KNOWN_SKILLS