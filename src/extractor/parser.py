import re
from typing import List

from src.models.skill import Skill
from src.models.experience import Experience
from src.models.education import Education


class ResumeParser:

    # ---------- Basic Information ----------
    @staticmethod
    def extract_name(text: str) -> str:
        """
        Extracts the candidate's name from the first non-empty line of the resume.
        Assumes the name appears at the top of the document.
        """
        for line in text.strip().splitlines():
            line = line.strip()
            if line and re.match(r'^[A-Za-z]+([\s\'-][A-Za-z]+){1,4}$', line):
                return line
        return ""

    @staticmethod
    def extract_email(text: str) -> str:
        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
        match = re.search(pattern, text)
        return match.group() if match else ""

    @staticmethod
    def extract_phone(text: str) -> str:
        pattern = r"\+?[\d][\d\s\-().]{8,15}"
        match = re.search(pattern, text)
        return match.group().strip() if match else ""

    @staticmethod
    def extract_headline(text: str) -> str:
        """
        Extracts the professional headline — typically the second non-empty line
        after the name (e.g. 'Senior Software Engineer | Python Developer').
        """
        lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
        for line in lines[1:4]:
            if re.search(r'(engineer|developer|analyst|manager|designer|architect|consultant|scientist|lead|specialist)', line, re.IGNORECASE):
                return line
        return ""

    @staticmethod
    def extract_location(text: str) -> str:
        """
        Extracts city/state/country patterns from the resume text.
        Examples: 'New York, NY', 'London, UK', 'Bangalore, India'
        """
        pattern = r'\b([A-Z][a-zA-Z\s]+),\s*([A-Z]{2}|[A-Za-z]+)\b'
        match = re.search(pattern, text)
        return match.group() if match else ""

    # ---------- Professional Links ----------
    @staticmethod
    def extract_linkedin(text: str) -> str:
        pattern = r'(https?://)?(www\.)?linkedin\.com/in/[A-Za-z0-9\-_%]+'
        match = re.search(pattern, text)
        return match.group() if match else ""

    @staticmethod
    def extract_github(text: str) -> str:
        pattern = r'(https?://)?(www\.)?github\.com/[A-Za-z0-9\-_]+'
        match = re.search(pattern, text)
        return match.group() if match else ""

    @staticmethod
    def extract_portfolio(text: str) -> str:
        """
        Extracts portfolio or personal website URLs, excluding LinkedIn and GitHub.
        """
        pattern = r'(https?://[^\s,]+)'
        matches = re.findall(pattern, text)
        for url in matches:
            if 'linkedin.com' not in url and 'github.com' not in url:
                return url
        return ""

    # ---------- Skills ----------
    @staticmethod
    def extract_skills(text: str) -> List[Skill]:
        """
        Extracts skills from the 'Skills' section of the resume.
        Stops at the next known section header to avoid bleeding into Experience etc.
        """
        skills = []
        # Stop when any other section header is encountered
        section_headers = r'(?:experience|work experience|employment|education|academic|projects|certifications|achievements|summary|objective|languages|references)'
        skill_section_pattern = r'(?:skills|technical skills|core competencies)[:\-]?\s*(.*?)(?=\n\s*' + section_headers + r'|\Z)'
        section_match = re.search(skill_section_pattern, text, re.IGNORECASE | re.DOTALL)

        if section_match:
            raw = section_match.group(1)
            # Split by comma, pipe, bullet, newline
            tokens = re.split(r'[,|\n•\-–]+', raw)
            for token in tokens:
                token = token.strip()
                if token and len(token) <= 50:
                    skills.append(Skill(name=token, confidence=80, sources=["resume"]))

        return skills

    # ---------- Experience ----------
    @staticmethod
    def extract_experience(text: str) -> List[Experience]:
        """
        Extracts work experience blocks from the resume.
        Stops at the next known section header.
        Structure expected: Company -> Title -> Date Range -> (optional summary lines)
        """
        experiences = []
        section_headers = r'(?:education|academic|skills|technical skills|projects|certifications|achievements|languages|references|summary|objective)'
        section_pattern = r'(?:experience|work experience|employment)[:\-]?\s*(.*?)(?=\n\s*' + section_headers + r'|\Z)'
        section_match = re.search(section_pattern, text, re.IGNORECASE | re.DOTALL)

        if not section_match:
            return experiences

        raw = section_match.group(1).strip()
        date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.?\s*\d{4}|\d{4})\s*[-–]\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.?\s*\d{4}|\d{4}|Present|Current)'

        # Split into blocks by detecting a date line as the boundary of each entry
        lines = [l.strip() for l in raw.splitlines() if l.strip()]

        i = 0
        while i < len(lines):
            # Look for a date line to anchor an experience entry
            date_match = re.search(date_pattern, lines[i], re.IGNORECASE)
            if date_match:
                exp = Experience()
                exp.start_date = date_match.group(1).strip()
                exp.end_date = date_match.group(2).strip()
                # Company is the line before date (i-2), title is the line before date (i-1)
                if i >= 2:
                    exp.company = lines[i - 2]
                    exp.title = lines[i - 1]
                elif i == 1:
                    exp.company = lines[i - 1]
                # Collect summary lines after the date line
                summary_lines = []
                j = i + 1
                while j < len(lines) and not re.search(date_pattern, lines[j], re.IGNORECASE):
                    summary_lines.append(lines[j])
                    j += 1
                exp.summary = " ".join(summary_lines)
                experiences.append(exp)
                i = j
            else:
                i += 1

        return experiences

    @staticmethod
    def extract_years_of_experience(text: str) -> float:
        """
        Extracts total years of experience by summing up all date ranges found in the resume.
        Falls back to scanning for explicit mentions like '5 years of experience'.
        """
        # Try explicit mention first
        explicit = re.search(r'(\d+)\+?\s*years?\s+of\s+experience', text, re.IGNORECASE)
        if explicit:
            return float(explicit.group(1))

        # Calculate from date ranges
        import datetime
        date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.?\s*\d{4})\s*[-–]\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.?\s*\d{4}|Present|Current)'
        matches = re.findall(date_pattern, text, re.IGNORECASE)

        total_months = 0
        current_year = datetime.datetime.now().year
        current_month = datetime.datetime.now().month

        for start_str, end_str in matches:
            try:
                start = re.search(r'(\d{4})', start_str)
                start_year = int(start.group(1)) if start else None
                start_month_match = re.search(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)', start_str, re.IGNORECASE)
                month_map = {m: i+1 for i, m in enumerate(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])}
                start_month = month_map.get(start_month_match.group(1)[:3].capitalize(), 1) if start_month_match else 1

                if re.search(r'present|current', end_str, re.IGNORECASE):
                    end_year, end_month = current_year, current_month
                else:
                    end = re.search(r'(\d{4})', end_str)
                    end_year = int(end.group(1)) if end else None
                    end_month_match = re.search(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)', end_str, re.IGNORECASE)
                    end_month = month_map.get(end_month_match.group(1)[:3].capitalize(), 12) if end_month_match else 12

                if start_year and end_year:
                    total_months += (end_year - start_year) * 12 + (end_month - start_month)
            except Exception:
                continue

        return round(total_months / 12, 1) if total_months > 0 else 0.0

    # ---------- Education ----------
    @staticmethod
    def extract_education(text: str) -> List[Education]:
        """
        Extracts education entries from the resume.
        Looks for degree keywords and associated institution and year.
        """
        educations = []
        degree_pattern = r'\b(B\.?S\.?|B\.?E\.?|B\.?Tech\.?|M\.?S\.?|M\.?E\.?|M\.?Tech\.?|MBA|Ph\.?D\.?|Bachelor|Master|Doctorate)\b'
        year_pattern = r'\b(19|20)\d{2}\b'

        section_pattern = r'(?:education|academic background|qualifications)[:\-]?\s*(.*?)(?:\n{2,}(?:[A-Z]|\Z))'
        section_match = re.search(section_pattern, text, re.IGNORECASE | re.DOTALL)

        raw = section_match.group(1) if section_match else text
        blocks = re.split(r'\n{2,}', raw.strip())

        for block in blocks:
            degree_match = re.search(degree_pattern, block, re.IGNORECASE)
            if not degree_match:
                continue

            edu = Education()
            edu.degree = degree_match.group().strip()

            # Extract field of study (e.g., "in Computer Science")
            field_match = re.search(r'(?:in|of)\s+([A-Za-z\s]+?)(?:\n|,|\.|\Z)', block, re.IGNORECASE)
            edu.field = field_match.group(1).strip() if field_match else ""

            # Extract year
            years = re.findall(year_pattern, block)
            edu.end_year = years[-1] if years else ""

            # Extract institution — line that doesn't contain the degree
            lines = [l.strip() for l in block.splitlines() if l.strip()]
            for line in lines:
                if not re.search(degree_pattern, line, re.IGNORECASE) and len(line) > 3:
                    edu.institution = line
                    break

            educations.append(edu)

        return educations
