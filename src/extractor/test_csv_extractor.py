from src.extractor.pdf_extractor import PDFExtractor

extractor = PDFExtractor()

candidate = extractor.extract("D:\\Candidate-Data-Transformation-System\\data\\input\\resume1.pdf")

print(candidate)