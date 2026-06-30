import phonenumbers

from src.normalization.normalizer import Normalizer


class PhoneNormalizer(Normalizer):

    def normalize(self, phones):

        normalized = []

        for phone in phones:

            try:

                parsed = phonenumbers.parse(phone, "IN")

                phone = phonenumbers.format_number(
                    parsed,
                    phonenumbers.PhoneNumberFormat.E164
                )

                if phone not in normalized:
                    normalized.append(phone)

            except:
                continue

        return normalized