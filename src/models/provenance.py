from dataclasses import dataclass


@dataclass
class Provenance:
    field: str = ""
    value: str = ""
    source: str = ""
    method: str = ""