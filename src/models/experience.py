from dataclasses import dataclass


@dataclass
class Experience:
    company: str = ""
    title: str = ""
    start_date: str = ""
    end_date: str = ""
    summary: str = ""