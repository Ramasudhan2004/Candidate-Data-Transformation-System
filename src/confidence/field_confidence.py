from src.confidence.confidence_rules import FIELD_METHOD_CONFIDENCE


class FieldConfidence:

    @staticmethod
    def calculate(method):

        return FIELD_METHOD_CONFIDENCE.get(method, 50)