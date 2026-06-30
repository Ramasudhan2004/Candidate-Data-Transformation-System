from dataclasses import dataclass


@dataclass
class Location:
    city: str = ""
    region: str = ""
    country: str = ""