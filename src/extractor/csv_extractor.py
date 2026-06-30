import pandas as pd

from src.extractor.base_extractor import BaseExtractor
from src.models.candidate import Candidate
from src.provenance.provenance_manager import ProvenanceManager
from src.provenance.source_type import SourceType


class CSVExtractor(BaseExtractor):

    def __init__(self):
        self.provenance = ProvenanceManager()

    def extract(self, file_path: str):

        candidates = []

        df = pd.read_csv(file_path)

        for _, row in df.iterrows():

            candidate = Candidate()

            candidate.candidate_id = str(row["candidate_id"])

            # Full Name
            candidate.full_name = row["full_name"]
            self.provenance.add(
                candidate,
                field="full_name",
                value=row["full_name"],
                source=SourceType.CSV.value,
                method="CSV Column Mapping"
            )

            # Email
            candidate.emails.append(row["email"])
            self.provenance.add(
                candidate,
                field="emails",
                value=row["email"],
                source=SourceType.CSV.value,
                method="CSV Column Mapping"
            )

            # Phone
            candidate.phones.append(row["phone"])
            self.provenance.add(
                candidate,
                field="phones",
                value=row["phone"],
                source=SourceType.CSV.value,
                method="CSV Column Mapping"
            )

            # Location
            candidate.location.city = row["city"]
            candidate.location.region = row["region"]
            candidate.location.country = row["country"]
            self.provenance.add(
                candidate,
                field="location",
                value=f"{row['city']}, {row['region']}, {row['country']}",
                source=SourceType.CSV.value,
                method="CSV Column Mapping"
            )

            # Headline
            candidate.headline = row["headline"]
            self.provenance.add(
                candidate,
                field="headline",
                value=row["headline"],
                source=SourceType.CSV.value,
                method="CSV Column Mapping"
            )

            # Years of Experience
            candidate.years_experience = int(row["years_experience"])
            self.provenance.add(
                candidate,
                field="years_experience",
                value=str(row["years_experience"]),
                source=SourceType.CSV.value,
                method="CSV Column Mapping"
            )

            candidates.append(candidate)

        return candidates
