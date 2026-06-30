from dataclasses import asdict


class CandidateSerializer:

    @staticmethod
    def serialize(candidate):

        return asdict(candidate)