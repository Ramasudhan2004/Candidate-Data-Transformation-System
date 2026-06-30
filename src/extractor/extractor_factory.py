from pathlib import Path

from src.extractor.pdf_extractor import PDFExtractor
from src.extractor.csv_extractor import CSVExtractor
from src.extractor.docx_extractor import DOCXExtractor
from src.extractor.json_extractor import JSONExtractor


class ExtractorFactory:

    @staticmethod
    def get_extractor(file_path):

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return PDFExtractor()

        elif extension == ".docx":
            return DOCXExtractor()

        elif extension == ".csv":
            return CSVExtractor()

        elif extension == ".json":
            return JSONExtractor()

        else:
            raise Exception("Unsupported File")