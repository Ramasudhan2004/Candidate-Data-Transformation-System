from datetime import datetime

from src.validation.validator import Validator


class DateValidator(Validator):

    FORMATS = [
        "%Y",
        "%b %Y",
        "%B %Y",
        "%m/%Y",
        "%d/%m/%Y",
        "%Y-%m-%d"
    ]

    def validate(self, date: str) -> bool:

        if not date:
            return False

        if date.lower() == "present":
            return True

        for fmt in self.FORMATS:
            try:
                datetime.strptime(date, fmt)
                return True
            except ValueError:
                continue

        return False