from abc import ABC, abstractmethod


class Normalizer(ABC):

    @abstractmethod
    def normalize(self, value):
        pass