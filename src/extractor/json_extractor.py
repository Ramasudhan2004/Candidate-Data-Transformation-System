import json

from src.extractor.base_extractor import BaseExtractor
from src.models.candidate import Candidate
from src.models.skill import Skill
from src.models.experience import Experience
from src.models.education import Education
from src.provenance.provenance_manager import ProvenanceManager
from src.provenance.source_type import SourceType


class JSONExtractor(BaseExtractor):

    def __init__(self):
        self.provenance = ProvenanceManager()

    def extract(self, file_path: str) -> Candidate:

        candidate = Candidate()

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Full Name
        name = data.get("full_name", "")
        candidate.full_name = name
        if name:
            self.provenance.add(candidate, field="full_name", value=name,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Headline
        headline = data.get("headline", "")
        candidate.headline = headline
        if headline:
            self.provenance.add(candidate, field="headline", value=headline,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Years of Experience
        years = data.get("years_experience", 0)
        candidate.years_experience = years
        if years:
            self.provenance.add(candidate, field="years_experience", value=str(years),
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Emails
        for email in data.get("emails", []):
            candidate.emails.append(email)
            self.provenance.add(candidate, field="emails", value=email,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Phones
        for phone in data.get("phones", []):
            candidate.phones.append(phone)
            self.provenance.add(candidate, field="phones", value=phone,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Location
        location = data.get("location", {})
        if location:
            candidate.location.city = location.get("city", "")
            candidate.location.region = location.get("region", "")
            candidate.location.country = location.get("country", "")
            self.provenance.add(candidate, field="location",
                                value=f"{candidate.location.city}, {candidate.location.region}, {candidate.location.country}",
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Professional Links
        links = data.get("links", {})
        if links.get("linkedin"):
            candidate.links.linkedin = links["linkedin"]
            self.provenance.add(candidate, field="links.linkedin", value=links["linkedin"],
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        if links.get("github"):
            candidate.links.github = links["github"]
            self.provenance.add(candidate, field="links.github", value=links["github"],
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        if links.get("portfolio"):
            candidate.links.portfolio = links["portfolio"]
            self.provenance.add(candidate, field="links.portfolio", value=links["portfolio"],
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Skills
        for s in data.get("skills", []):
            skill = Skill(name=s.get("name", ""), confidence=s.get("confidence", 80),
                          sources=s.get("sources", [SourceType.JSON.value]))
            candidate.skills.append(skill)
            self.provenance.add(candidate, field="skills", value=skill.name,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Experience
        for e in data.get("experience", []):
            exp = Experience(company=e.get("company", ""), title=e.get("title", ""),
                             start_date=e.get("start_date", ""), end_date=e.get("end_date", ""),
                             summary=e.get("summary", ""))
            candidate.experience.append(exp)
            self.provenance.add(candidate, field="experience", value=exp.company,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        # Education
        for ed in data.get("education", []):
            edu = Education(institution=ed.get("institution", ""), degree=ed.get("degree", ""),
                            field=ed.get("field", ""), end_year=ed.get("end_year", ""))
            candidate.education.append(edu)
            self.provenance.add(candidate, field="education", value=edu.institution,
                                source=SourceType.JSON.value, method="JSON Field Mapping")

        return candidate
