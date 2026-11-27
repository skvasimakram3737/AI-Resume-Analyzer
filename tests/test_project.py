
import pytest

from resume_parser import extract_resume_text
from text_cleaner import clean_resume_text
from skill_extractor import extract_skills, get_all_skills
from job_matcher import match_jobs, get_top_recommendations
from roadmap_generator import generate_learning_roadmap


def test_text_cleaning():
    text = "PYTHON   MACHINE LEARNING"
    result = clean_resume_text(text)

    assert result == "python machine learning"


def test_skill_extraction():
    text = "I know Python, OpenCV, Git and Streamlit."

    skills = extract_skills(text)
    all_skills = get_all_skills(skills)

    assert "python" in all_skills
    assert "opencv" in all_skills
    assert "git" in all_skills
    assert "streamlit" in all_skills


def test_job_matching():
    resume = "python sql excel pandas power bi"

    skills = extract_skills(resume)
    results = match_jobs(resume, skills)

    assert len(results) == 5
    assert results[0]["job_role"] == "Data Analyst"
    assert results[0]["skill_coverage"] == 100.0


def test_top_recommendations():
    resume = "python machine learning opencv"

    skills = extract_skills(resume)
    results = match_jobs(resume, skills)
    top_three = get_top_recommendations(results, 3)

    assert len(top_three) == 3


def test_learning_roadmap():
    roadmap = generate_learning_roadmap(
        ["deep learning", "rag"]
    )

    assert len(roadmap) == 2
    assert roadmap[0]["skill"] == "deep learning"
    assert roadmap[1]["skill"] == "rag"


def test_empty_resume_rejected():
    with pytest.raises(ValueError):
        match_jobs("", [])


def test_docx_resume_parsing():
    text = extract_resume_text(
        "sample_resumes/sample_resume.docx"
    )

    assert "Sample Candidate" in text


def test_pdf_resume_parsing():
    text = extract_resume_text(
        "sample_resumes/sample_resume.pdf"
    )

    assert "Sample Candidate" in text


def test_invalid_file_rejected():
    with pytest.raises(ValueError):
        extract_resume_text(
            "sample_resumes/invalid_resume.txt"
        )
