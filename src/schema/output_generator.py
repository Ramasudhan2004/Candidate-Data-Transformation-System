import json
from dataclasses import asdict


class OutputGenerator:

    def generate(self, candidate, output_path):

        candidate_dict = asdict(candidate)

        with open(output_path, "w") as file:

            json.dump(candidate_dict, file, indent=4)