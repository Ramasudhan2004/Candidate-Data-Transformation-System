from src.normalization.normalizer import Normalizer


class LocationNormalizer(Normalizer):

    def normalize(self, location):

        location.city = location.city.title().strip()

        location.region = location.region.title().strip()

        location.country = location.country.title().strip()

        return location