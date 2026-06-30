from dataclasses import dataclass


@dataclass
class Education:
    institution: str = ""
    degree: str = ""
    field: str = ""
    end_year: str = ""