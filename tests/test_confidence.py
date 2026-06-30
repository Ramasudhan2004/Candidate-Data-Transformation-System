from src.models.candidate import Candidate
from src.models.provenance import Provenance

from src.confidence.candidate_confidence import CandidateConfidence


candidate = Candidate()

candidate.provenance.append(

    Provenance(

        field="email",

        value="barath@gmail.com",

        source="PDF",

        method="Regex Extraction"

    )

)

candidate.provenance.append(

    Provenance(

        field="phone",

        value="+919876543210",

        source="PDF",

        method="Regex Extraction"

    )

)

candidate.provenance.append(

    Provenance(

        field="skills",

        value="Python",

        source="PDF",

        method="Skill Dictionary Matching"

    )

)

processor = CandidateConfidence()

candidate = processor.process(candidate)

print(candidate.overall_confidence)