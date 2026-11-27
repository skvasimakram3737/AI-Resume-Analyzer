
# AI Resume Analyzer & Job Recommendation System

## Project Overview

A Python-based educational application that analyzes resumes and recommends suitable job roles based on technical skills.

The application identifies skills, calculates estimated job match scores, highlights missing skills, and generates personalized learning recommendations.

## Features

- PDF and DOCX resume upload.
- Resume text extraction and cleaning.
- Technical skill identification using a predefined skill dictionary.
- Job matching across five job roles.
- TF-IDF cosine similarity and skill coverage scoring.
- Top three job recommendations.
- Matched and missing skills identification.
- Personalized learning roadmap.
- Downloadable JSON analysis report.
- Resume file size validation.
- Temporary resume file processing.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- PyPDF
- Python-docx
- Plotly
- Pytest

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── requirements.txt
├── README.md
├── pytest.ini
├── .gitignore
├── architecture.mmd
├── architecture.png
│
├── data/
│   ├── job_roles.csv
│   └── skill_dictionary.csv
│
├── tests/
│   ├── test_project.py
│   └── test_cases.csv
│
└── sample_resumes/
    ├── sample_resume.pdf
    ├── sample_resume.docx
    ├── no_skills_resume.docx
    ├── empty_resume.pdf
    └── invalid_resume.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/skvasimakram3737/AI-Resume-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Application Workflow

1. Upload a PDF or DOCX resume.
2. Validate the uploaded file.
3. Extract resume text.
4. Clean and normalize the extracted text.
5. Identify technical skills.
6. Load predefined job role requirements.
7. Compare resume skills with job requirements.
8. Calculate estimated match scores using TF-IDF similarity and skill coverage.
9. Display the top three job recommendations.
10. Select a target job role.
11. Identify matched and missing skills.
12. Generate a learning roadmap.
13. Download the JSON analysis report.

## Available Job Roles

The application currently supports five predefined job roles:

1. Data Analyst
2. Machine Learning Engineer
3. AI Engineer
4. NLP Engineer
5. Computer Vision Engineer

## Matching Methodology

The application uses two matching techniques:

- TF-IDF cosine similarity to compare resume text with job requirements.
- Skill coverage to measure the percentage of required skills identified in the resume.

The final estimated match score combines:

- 70% TF-IDF similarity.
- 30% Skill coverage.

These scores are educational estimates and do not represent hiring probability.

## Testing

### Automated Testing

Run the automated test suite:

```bash
pytest -v
```

The current automated test suite contains 9 tests covering:

- Text cleaning.
- Skill extraction.
- Job matching.
- Top three recommendations.
- Learning roadmap generation.
- Empty resume handling.
- PDF parsing.
- DOCX parsing.
- Invalid file validation.

### Manual Testing

The project includes a manual testing sheet:

`tests/test_cases.csv`

It contains 15 test cases covering valid and invalid uploads, skill extraction, matching, recommendations, missing skills, roadmap generation, JSON reports, and file-size validation.

## Responsible AI

- Match scores are estimates based on resume text and predefined job-related skills.
- Scores are not hiring decisions or guarantees of employment.
- Missing keywords do not necessarily mean that a candidate lacks a skill.
- The application is intended for educational and career guidance purposes.
- Users should avoid uploading confidential personal information unnecessarily.

## Limitations

- Skill recognition depends on the predefined skill dictionary.
- Unrecognized skills may not be identified.
- Scores depend on the available job-role dataset and matching methodology.
- Scanned PDFs without extractable text are not supported by the current extraction workflow.
- Recommendations are limited to the five predefined job roles.

## Future Enhancements

- Expand the job-role and skill datasets.
- Improve skill recognition using advanced NLP models.
- Add more job categories.
- Integrate live job listings.
- Deploy the application online.

## Author

**Shaik Vasim Akram**

B.Tech – CSM (AI & ML)

GitHub: https://github.com/skvasimakram3737

LinkedIn: https://www.linkedin.com/in/shaik-vasim-akram-980b1032a/

---

**Project:** AI Resume Analyzer & Job Recommendation System

**Purpose:** Educational and career guidance.
