from src.models.candidate import Candidate
from src.provenance.provenance_manager import ProvenanceManager

candidate = Candidate()

manager = ProvenanceManager()

manager.add(
    candidate,
    field="emails",
    value="barath@gmail.com",
    source="Resume",
    method="Regex Extraction"
)

manager.add(
    candidate,
    field="phones",
    value="+919876543210",
    source="Resume",
    method="Regex Extraction"
)

for item in candidate.provenance:
    print(item)