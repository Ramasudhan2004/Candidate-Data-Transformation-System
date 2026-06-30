from src.models.provenance import Provenance


class ProvenanceTracker:

    @staticmethod
    def create(field, value, source, method):

        return Provenance(

            field=field,

            value=value,

            source=source,

            method=method

        )