import json
from dataclasses import asdict


class JsonGenerator:

    @staticmethod
    def generate(data):

        if isinstance(data, list):

            output = [

                asdict(candidate)

                for candidate in data

            ]

        else:

            output = asdict(data)

        return json.dumps(

            output,

            indent=4,

            ensure_ascii=False

        )