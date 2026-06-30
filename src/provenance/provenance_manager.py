from src.provenance.provenance_tracker import ProvenanceTracker


class ProvenanceManager:

    def add(self,
            candidate,
            field,
            value,
            source,
            method):

        candidate.provenance.append(

            ProvenanceTracker.create(

                field,

                value,

                source,

                method

            )

        )