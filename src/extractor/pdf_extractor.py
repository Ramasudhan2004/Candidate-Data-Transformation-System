import pdfplumber

from src.extractor.base_extractor import BaseExtractor
from src.extractor.parser import ResumeParser
from src.models.candidate import Candidate
from src.provenance.provenance_manager import ProvenanceManager
from src.provenance.source_type import SourceType


class PDFExtractor(BaseExtractor):
    def __init__(self):

        self.provenance = ProvenanceManager()

    def extract(self, file_path):

        candidate = Candidate()

        text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        # Basic Information
        name = ResumeParser.extract_name(text)
        candidate.full_name = name
        self.provenance.add(
            candidate,
            field="full_name",
            value=name,
            source=SourceType.PDF.value,
            method="Header Parsing"
        )

        headline = ResumeParser.extract_headline(text)
        candidate.headline = headline
        if headline:
            self.provenance.add(
                candidate,
                field="headline",
                value=headline,
                source=SourceType.PDF.value,
                method="Header Parsing"
            )

        years = ResumeParser.extract_years_of_experience(text)
        candidate.years_experience = years
        if years:
            self.provenance.add(
                candidate,
                field="years_experience",
                value=str(years),
                source=SourceType.PDF.value,
                method="Date Range Calculation"
            )

        email = ResumeParser.extract_email(text)
        if email:
            candidate.emails.append(email)
            self.provenance.add(
                candidate,
                field="emails",
                value=email,
                source=SourceType.PDF.value,
                method="Regex Extraction"
            )

        phone = ResumeParser.extract_phone(text)
        if phone:
            candidate.phones.append(phone)
            self.provenance.add(
                candidate,
                field="phones",
                value=phone,
                source=SourceType.PDF.value,
                method="Regex Extraction"
            )

        # Location
        location_str = ResumeParser.extract_location(text)
        if location_str:
            parts = [p.strip() for p in location_str.split(",")]
            candidate.location.city = parts[0] if len(parts) > 0 else ""
            candidate.location.region = parts[1] if len(parts) > 1 else ""
            candidate.location.country = parts[2] if len(parts) > 2 else ""
            self.provenance.add(
                candidate,
                field="location",
                value=location_str,
                source=SourceType.PDF.value,
                method="Regex Extraction"
            )

        # Professional Links
        linkedin = ResumeParser.extract_linkedin(text)
        candidate.links.linkedin = linkedin
        if linkedin:
            self.provenance.add(
                candidate,
                field="links.linkedin",
                value=linkedin,
                source=SourceType.PDF.value,
                method="URL Pattern Matching"
            )

        github = ResumeParser.extract_github(text)
        candidate.links.github = github
        if github:
            self.provenance.add(
                candidate,
                field="links.github",
                value=github,
                source=SourceType.PDF.value,
                method="URL Pattern Matching"
            )

        portfolio = ResumeParser.extract_portfolio(text)
        candidate.links.portfolio = portfolio
        if portfolio:
            self.provenance.add(
                candidate,
                field="links.portfolio",
                value=portfolio,
                source=SourceType.PDF.value,
                method="URL Pattern Matching"
            )

        # Skills, Experience, Education
        candidate.skills = ResumeParser.extract_skills(text)
        for skill in candidate.skills:
            self.provenance.add(
                candidate,
                field="skills",
                value=skill.name,
                source=SourceType.PDF.value,
                method="Skill Dictionary Matching"
            )

        candidate.experience = ResumeParser.extract_experience(text)
        for exp in candidate.experience:
            self.provenance.add(
                candidate,
                field="experience",
                value=exp.company,
                source=SourceType.PDF.value,
                method="Section Parsing"
            )

        candidate.education = ResumeParser.extract_education(text)
        for edu in candidate.education:
            self.provenance.add(
                candidate,
                field="education",
                value=edu.institution,
                source=SourceType.PDF.value,
                method="Section Parsing"
            )

        return candidate
