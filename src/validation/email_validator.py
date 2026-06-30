import re

from src.validation.validator import Validator


class EmailValidator(Validator):

    EMAIL_PATTERN = re.compile(
        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    def validate(self, email: str) -> bool:
        if not email:
            return False

        return bool(self.EMAIL_PATTERN.match(email))