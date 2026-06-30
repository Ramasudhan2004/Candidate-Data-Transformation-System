from src.confidence.confidence_calculator import ConfidenceCalculator


class CandidateConfidence:

    def __init__(self):

        self.calculator = ConfidenceCalculator()

    def process(self, candidate):

        return self.calculator.calculate(candidate)