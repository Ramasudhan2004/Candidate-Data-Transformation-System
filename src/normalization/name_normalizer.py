from src.normalization.normalizer import Normalizer


class NameNormalizer(Normalizer):

    def normalize(self, name: str):

        if not name:
            return ""

        name = name.strip()

        name = " ".join(name.split())

        return name.title()