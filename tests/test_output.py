from src.models.candidate import Candidate

from src.output.json_generator import JsonGenerator

from src.output.output_writer import OutputWriter


candidate = Candidate()

candidate.candidate_id = "C001"

candidate.full_name = "Barath Kumar"

candidate.emails = [

    "barath@gmail.com"

]

candidate.overall_confidence = 95

json_data = JsonGenerator.generate(candidate)

print(json_data)

OutputWriter.write(

    json_data,

    "output/canonical_output.json"

)

print("JSON Created Successfully")