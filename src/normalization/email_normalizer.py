from src.normalization.normalizer import Normalizer


class EmailNormalizer(Normalizer):

    def normalize(self, emails):

        normalized = []

        for email in emails:

            email = email.strip().lower()

            if email not in normalized:
                normalized.append(email)

        return normalized