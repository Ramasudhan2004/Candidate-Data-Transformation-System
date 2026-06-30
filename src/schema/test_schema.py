from src.models.candidate import Candidate
from src.schema.output_generator import OutputGenerator

candidate = Candidate()

candidate.candidate_id = "CAND-1001"

candidate.full_name = "Barath Kumar"

candidate.emails.append("barath@gmail.com")

generator = OutputGenerator()

generator.generate(candidate,
                   "data/output/canonical_output.json")

print("Done")