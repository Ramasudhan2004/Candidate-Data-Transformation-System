from docx import Document

from src.extractor.base_extractor import BaseExtractor
from src.extractor.parser import ResumeParser
from src.models.candidate import Candidate
from src.provenance.provenance_manager import ProvenanceManager
from src.provenance.source_type import SourceType


class DOCXExtractor(BaseExtractor):

    def __init__(self):
        self.provenance = ProvenanceManager()

    def extract(self, file_path: str) -> Candidate:

        candidate = Candidate()

        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])

        # Full Name
        name = ResumeParser.extract_name(text)
        candidate.full_name = name
        if name:
            self.provenance.add(candidate, field="full_name", value=name,
                                source=SourceType.DOCX.value, method="Header Parsing")

        # Headline
        headline = ResumeParser.extract_headline(text)
        candidate.headline = headline
        if headline:
            self.provenance.add(candidate, field="headline", value=headline,
                                source=SourceType.DOCX.value, method="Header Parsing")

        # Years of Experience
        years = ResumeParser.extract_years_of_experience(text)
        candidate.years_experience = years
        if years:
            self.provenance.add(candidate, field="years_experience", value=str(years),
                                source=SourceType.DOCX.value, method="Date Range Calculation")

        # Email
        email = ResumeParser.extract_email(text)
        if email:
            candidate.emails.append(email)
            self.provenance.add(candidate, field="emails", value=email,
                                source=SourceType.DOCX.value, method="Regex Extraction")

        # Phone
        phone = ResumeParser.extract_phone(text)
        if phone:
            candidate.phones.append(phone)
            self.provenance.add(candidate, field="phones", value=phone,
                                source=SourceType.DOCX.value, method="Regex Extraction")

        # Location
        location_str = ResumeParser.extract_location(text)
        if location_str:
            parts = [p.strip() for p in location_str.split(",")]
            candidate.location.city = parts[0] if len(parts) > 0 else ""
            candidate.location.region = parts[1] if len(parts) > 1 else ""
            candidate.location.country = parts[2] if len(parts) > 2 else ""
            self.provenance.add(candidate, field="location", value=location_str,
                                source=SourceType.DOCX.value, method="Regex Extraction")

        # Professional Links
        linkedin = ResumeParser.extract_linkedin(text)
        candidate.links.linkedin = linkedin
        if linkedin:
            self.provenance.add(candidate, field="links.linkedin", value=linkedin,
                                source=SourceType.DOCX.value, method="URL Pattern Matching")

        github = ResumeParser.extract_github(text)
        candidate.links.github = github
        if github:
            self.provenance.add(candidate, field="links.github", value=github,
                                source=SourceType.DOCX.value, method="URL Pattern Matching")

        portfolio = ResumeParser.extract_portfolio(text)
        candidate.links.portfolio = portfolio
        if portfolio:
            self.provenance.add(candidate, field="links.portfolio", value=portfolio,
                                source=SourceType.DOCX.value, method="URL Pattern Matching")

        # Skills
        candidate.skills = ResumeParser.extract_skills(text)
        for skill in candidate.skills:
            self.provenance.add(candidate, field="skills", value=skill.name,
                                source=SourceType.DOCX.value, method="Skill Dictionary Matching")

        # Experience
        candidate.experience = ResumeParser.extract_experience(text)
        for exp in candidate.experience:
            self.provenance.add(candidate, field="experience", value=exp.company,
                                source=SourceType.DOCX.value, method="Section Parsing")

        # Education
        candidate.education = ResumeParser.extract_education(text)
        for edu in candidate.education:
            self.provenance.add(candidate, field="education", value=edu.institution,
                                source=SourceType.DOCX.value, method="Section Parsing")

        return candidate
