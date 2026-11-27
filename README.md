# AI Resume Analyzer & Job Recommendation System



## Project Overview



A Python-based educational application that analyzes resumes and recommends suitable job roles based on technical skills.



The application identifies skills, calculates estimated job match scores, highlights missing skills and generates personalized learning recommendations.



## Features



- PDF and DOCX resume upload.

- Resume text extraction and cleaning.

- Technical skill identification.

- Job matching across five job roles.

- TF-IDF cosine similarity and skill coverage scoring.

- Top three job recommendations.

- Matched and missing skills identification.

- Personalized learning roadmap.

- Downloadable JSON analysis report.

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

ai_resume_analyzer/

├── app.py

├── resume_parser.py

├── text_cleaner.py

├── skill_extractor.py

├── job_matcher.py

├── roadmap_generator.py

├── requirements.txt

├── README.md

├── pytest.ini

├── data/

│   ├── job_roles.csv

│   └── skill_dictionary.csv

├── tests/

│   ├── test_project.py

│   └── test_cases.csv

├── reports/

└── sample_resumes/

```



## Installation



Clone the repository:



```bash

git clone YOUR_GITHUB_REPOSITORY_URL

cd ai_resume_analyzer

```



Create and activate a virtual environment:



```bash

python -m venv .venv

.venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



## Run Application



```bash

streamlit run app.py

```



## Application Workflow



1. Upload a PDF or DOCX resume.

2. Extract resume text.

3. Clean and normalize text.

4. Identify technical skills.

5. Compare skills with job requirements.

6. Calculate estimated match scores.

7. Display top three job recommendations.

8. Identify missing skills.

9. Generate a learning roadmap.

10. Download the JSON report.



## Available Job Roles



- Data Analyst

- Machine Learning Engineer

- AI Engineer

- NLP Engineer

- Computer Vision Engineer



## Testing



Run automated tests:



```bash

pytest -v

```



The current automated test suite contains six test cases.



## Responsible AI



Match scores are estimates based on resume text and predefined job-related skills. They are not hiring decisions or guarantees of employment.



This application is intended for educational and career guidance purposes.



## Limitations



- Skill recognition depends on the predefined skill dictionary.

- Unrecognized skills may not be identified.

- Scores depend on the available job-role dataset.

- Scanned PDFs without extractable text are not supported by the current extraction workflow.



## Author



Shaik Vasim Akram



B.Tech - CSM (AI & ML)



