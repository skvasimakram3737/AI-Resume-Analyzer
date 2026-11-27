
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_job_roles(csv_path="data/job_roles.csv"):
    """Load and validate the job-role dataset."""

    path = Path(csv_path)

    if not path.exists():
        raise FileNotFoundError(f"Job dataset not found: {csv_path}")

    job_data = pd.read_csv(path)

    required_columns = {"job_role", "required_skills"}

    if not required_columns.issubset(job_data.columns):
        raise ValueError(
            "CSV must contain job_role and required_skills columns."
        )

    if job_data.empty:
        raise ValueError("Job-role dataset is empty.")

    return job_data


def match_jobs(resume_text, extracted_skills, csv_path="data/job_roles.csv"):
    """Calculate job match scores and identify skill gaps."""

    if not isinstance(resume_text, str) or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if isinstance(extracted_skills, dict):
        resume_skills = {
            skill.lower()
            for skills in extracted_skills.values()
            for skill in skills
        }
    else:
        resume_skills = {
            skill.lower() for skill in extracted_skills
        }

    job_data = load_job_roles(csv_path)
    results = []

    for _, job in job_data.iterrows():

        role = job["job_role"]

        required_skills = [
            skill.strip().lower()
            for skill in job["required_skills"].split(";")
            if skill.strip()
        ]

        if not required_skills:
            continue

        matched_skills = [
            skill for skill in required_skills
            if skill in resume_skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in resume_skills
        ]

        # Required-skill coverage percentage
        skill_coverage = (
            len(matched_skills) / len(required_skills)
        ) * 100

        # TF-IDF cosine similarity
        job_description = " ".join(required_skills)

        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform([
            resume_text.lower(),
            job_description
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        tfidf_score = float(similarity) * 100

        # Combined score
        match_score = (
            0.70 * tfidf_score
            + 0.30 * skill_coverage
        )

        results.append({
            "job_role": role,
            "match_score": round(match_score, 2),
            "tfidf_score": round(tfidf_score, 2),
            "skill_coverage": round(skill_coverage, 2),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "required_skills": required_skills
        })

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return results


def get_top_recommendations(results, top_n=3):
    """Return the top suitable job recommendations."""

    if top_n < 1:
        raise ValueError("top_n must be at least 1.")

    return results[:top_n]
