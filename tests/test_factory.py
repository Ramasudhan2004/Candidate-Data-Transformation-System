from src.extractor.extractor_factory import ExtractorFactory

extractor = ExtractorFactory.get_extractor(
    "resume.pdf"
)

print(type(extractor))