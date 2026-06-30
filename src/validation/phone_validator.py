import phonenumbers

from src.validation.validator import Validator


class PhoneValidator(Validator):

    def validate(self, phone: str) -> bool:

        try:
            parsed = phonenumbers.parse(phone, None)

            return phonenumbers.is_valid_number(parsed)

        except:
            return False