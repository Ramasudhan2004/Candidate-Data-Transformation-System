from src.confidence.field_confidence import FieldConfidence


class ConfidenceCalculator:

    def calculate(self, candidate):

        scores = []

        for provenance in candidate.provenance:

            confidence = FieldConfidence.calculate(

                provenance.method

            )

            scores.append(confidence)

        if scores:

            candidate.overall_confidence = round(

                sum(scores) / len(scores)

            )

        else:

            candidate.overall_confidence = 0

        return candidate