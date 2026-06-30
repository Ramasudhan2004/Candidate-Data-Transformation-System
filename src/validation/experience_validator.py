from src.validation.validator import Validator
from src.validation.date_validator import DateValidator


class ExperienceValidator(Validator):

    def __init__(self):

        self.date_validator = DateValidator()

    def validate(self, experience):

        if not experience.company.strip():
            return False

        if not experience.title.strip():
            return False

        if not self.date_validator.validate(experience.start_date):
            return False

        if experience.end_date:

            if not self.date_validator.validate(experience.end_date):
                return False

        return True