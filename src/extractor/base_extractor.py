from abc import ABC, abstractmethod
from src.models.candidate import Candidate


class BaseExtractor(ABC):

    @abstractmethod
    def extract(self, file_path: str) -> Candidate:
        """
        Reads a file and returns a Candidate object.
        """
        pass