# Candidate Data Transformation System

## Overview

The Candidate Data Transformation System is a Python-based data pipeline that reads candidate/resume data from multiple file formats (PDF, DOCX, CSV, JSON), extracts structured information, validates, normalizes, merges duplicates, scores confidence, and outputs a clean canonical JSON file.

---

## Project Structure

```
Candidate-Data-Transformation-System/
│
├── main.py                         # Pipeline entry point
├── requirements.txt
├── README.md
│
├── data/
│   ├── input/                      # Place input files here (PDF, DOCX, CSV, JSON)
│   ├── output/                     # canonical_output.json is saved here
│   └── logs/                       # Debug and raw text logs
│
├── src/
│   ├── models/                     # Data models (Candidate, Skill, Experience, etc.)
│   ├── extractor/                  # File readers and resume parser
│   ├── validation/                 # Field-level and candidate-level validation
│   ├── normalization/              # Field-level and candidate-level normalization
│   ├── merger/                     # Duplicate detection and merging
│   ├── confidence/                 # Confidence scoring
│   ├── provenance/                 # Provenance tracking
│   ├── output/                     # JSON generation and file writing
│   ├── schema/                     # Canonical schema definition
│   ├── constants/                  # Skill mappings and constants
│   └── utils/                      # File loader utility
│
└── tests/                          # Test files
```

---

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-repo/Candidate-Data-Transformation-System.git
cd Candidate-Data-Transformation-System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add Input Files

Place your resume/candidate files inside `data/input/`. Supported formats:
- `.pdf`
- `.docx`
- `.csv`
- `.json`

---

## Usage

Run the pipeline from the project root:

```bash
python -m main
```

The output JSON will be saved to:
```
data/output/canonical_output.json
```

---

## Pipeline Steps

The system processes candidates through **8 sequential steps**:

### Step 1 — File Loading
`src/utils/file_loader.py`

Scans the `data/input/` directory and returns all supported files (`.pdf`, `.docx`, `.csv`, `.json`).

---

### Step 2 — Extraction
`src/extractor/`

Each file is routed through `ExtractorFactory` which picks the correct extractor based on file extension:

| File Type | Extractor         | Method                        |
|-----------|-------------------|-------------------------------|
| `.pdf`    | `PDFExtractor`    | `pdfplumber` + `ResumeParser` |
| `.docx`   | `DOCXExtractor`   | `python-docx` + `ResumeParser`|
| `.csv`    | `CSVExtractor`    | `pandas` column mapping       |
| `.json`   | `JSONExtractor`   | `json.load()` field mapping   |

The `ResumeParser` (`src/extractor/parser.py`) uses regex to extract:
- Name, Email, Phone, Headline, Location
- LinkedIn, GitHub, Portfolio URLs
- Skills, Experience, Education
- Years of Experience

Every extracted field is tracked with **provenance** (source file type + extraction method).

---

### Step 3 — Validation
`src/validation/`

Each extracted candidate is validated before proceeding. Invalid candidates are skipped with an error message.

| Validator               | Responsibility                        |
|-------------------------|---------------------------------------|
| `EmailValidator`        | Validates email format                |
| `PhoneValidator`        | Validates phone number format         |
| `DateValidator`         | Validates date range consistency      |
| `ExperienceValidator`   | Validates experience entries          |
| `SkillValidator`        | Validates skill entries               |
| `CandidateValidator`    | Orchestrates all field validators     |

---

### Step 4 — Normalization
`src/normalization/`

Every valid candidate is normalized to a consistent format.

| Normalizer               | Responsibility                              |
|--------------------------|---------------------------------------------|
| `NameNormalizer`         | Title-cases names, removes extra spaces     |
| `EmailNormalizer`        | Lowercases and strips emails                |
| `PhoneNormalizer`        | Formats phone numbers consistently          |
| `LocationNormalizer`     | Standardizes city, region, country          |
| `SkillNormalizer`        | Lowercases and deduplicates skills          |
| `ExperienceNormalizer`   | Normalizes date formats in experience       |
| `CandidateNormalizer`    | Orchestrates all field normalizers          |

---

### Step 5 — Merging
`src/merger/`

Duplicate candidates across different source files are detected and merged into a single record.

| Component            | Responsibility                                              |
|----------------------|-------------------------------------------------------------|
| `DuplicateDetector`  | Detects duplicates by email, phone, or name                 |
| `MergeStrategy`      | Merges emails, phones, skills, experience, education, links |
| `ConflictResolver`   | Picks the best value when both candidates have a field      |
| `MergeEngine`        | Orchestrates detection and merging using O(1) index maps    |

---

### Step 6 — Confidence Scoring
`src/confidence/`

Each merged candidate receives an `overall_confidence` score (0–100%) based on how complete and reliable their data is.

| Component                | Responsibility                                      |
|--------------------------|-----------------------------------------------------|
| `ConfidenceRules`        | Defines rules and weights per field                 |
| `FieldConfidence`        | Calculates confidence score per individual field    |
| `ConfidenceCalculator`   | Aggregates field scores into an overall score       |
| `CandidateConfidence`    | Applies scoring to a full Candidate object          |

---

### Step 7 — JSON Generation
`src/output/`

The merged and scored candidates are serialized into a clean JSON format.

| Component        | Responsibility                                          |
|------------------|---------------------------------------------------------|
| `Serializer`     | Converts a `Candidate` dataclass into a dict            |
| `JsonGenerator`  | Converts a list of candidates into a JSON string        |
| `OutputWriter`   | Writes the JSON string to `data/output/canonical_output.json` |

---

### Step 8 — Output
Final output is saved to:
```
data/output/canonical_output.json
```

---

## Candidate Data Model

```python
Candidate:
    candidate_id      : str
    full_name         : str
    emails            : List[str]
    phones            : List[str]
    location          : Location(city, region, country)
    links             : Links(linkedin, github, portfolio, other)
    headline          : str
    years_experience  : int
    skills            : List[Skill(name, confidence, sources)]
    experience        : List[Experience(company, title, start_date, end_date, summary)]
    education         : List[Education(institution, degree, field, end_year)]
    provenance        : List[Provenance(field, value, source, method)]
    overall_confidence: int
```

---

## Provenance Tracking

Every field extracted carries a provenance record that tracks:
- `field` — which field was extracted (e.g. `emails`, `skills`)
- `value` — the extracted value
- `source` — where it came from (`PDF`, `CSV`, `DOCX`, `JSON`)
- `method` — how it was extracted (e.g. `Regex Extraction`, `CSV Column Mapping`)

Supported source types: `PDF`, `CSV`, `DOCX`, `JSON`, `Resume`, `LinkedIn`, `GitHub`, `API`

---

## Supported Input Formats

| Format | Notes                                                        |
|--------|--------------------------------------------------------------|
| PDF    | Text-based PDFs only. Scanned PDFs are not supported.        |
| DOCX   | Standard Word documents                                      |
| CSV    | Must contain columns: `candidate_id`, `full_name`, `email`, `phone`, `city`, `region`, `country`, `headline`, `years_experience` |
| JSON   | Must follow the canonical candidate schema                   |

---

## Dependencies

```
pdfplumber       # PDF text extraction
python-docx      # DOCX text extraction
pandas           # CSV reading
```

Install all:
```bash
pip install pdfplumber python-docx pandas
```

---

## Output Sample

```json
[
  {
    "candidate_id": "CAND-1001",
    "full_name": "Barath Kumar",
    "emails": ["barath@gmail.com"],
    "phones": ["+91 9876543210"],
    "location": {
      "city": "Chennai",
      "region": "Tamil Nadu",
      "country": "India"
    },
    "links": {
      "linkedin": "https://linkedin.com/in/barath",
      "github": "https://github.com/barath",
      "portfolio": ""
    },
    "headline": "Python Backend Developer",
    "years_experience": 3,
    "skills": [
      { "name": "Python", "confidence": 95, "sources": ["PDF"] }
    ],
    "experience": [
      {
        "company": "ABC Technologies",
        "title": "Python Developer",
        "start_date": "Jan 2022",
        "end_date": "Present",
        "summary": ""
      }
    ],
    "education": [
      {
        "institution": "Anna University",
        "degree": "B.E",
        "field": "Computer Science",
        "end_year": "2021"
      }
    ],
    "overall_confidence": 85
  }
]
```
