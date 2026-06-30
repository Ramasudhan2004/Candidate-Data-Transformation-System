from src.normalization.normalizer import Normalizer


class ExperienceNormalizer(Normalizer):

    def normalize(self, experiences):

        for exp in experiences:

            exp.company = exp.company.title().strip()

            exp.title = exp.title.title().strip()

            exp.summary = exp.summary.strip()

        return experiences