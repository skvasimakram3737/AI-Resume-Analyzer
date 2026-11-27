
import re


SKILL_DICTIONARY = {
    "programming_languages": [
        "python", "java", "c++", "c#", "javascript",
        "typescript", "c", "r", "php", "go", "ruby", "sql"
    ],

    "data_analysis": [
        "pandas", "numpy", "excel", "power bi", "tableau",
        "data analysis", "data visualization", "statistics",
        "matplotlib", "seaborn", "data cleaning"
    ],

    "machine_learning": [
        "machine learning", "deep learning", "scikit-learn",
        "tensorflow", "pytorch", "nlp", "computer vision",
        "opencv", "cnn", "yolo", "neural networks",
        "supervised learning", "unsupervised learning"
    ],

    "web_and_backend": [
        "html", "css", "react", "node.js", "fastapi",
        "django", "flask", "rest api", "streamlit",
        "api development"
    ],

    "tools_and_cloud": [
        "git", "github", "docker", "aws", "azure",
        "linux", "mysql", "mongodb", "postgresql",
        "kubernetes"
    ],

    "ai_and_llm": [
        "llm", "rag", "generative ai", "transformers",
        "hugging face", "langchain", "api",
        "prompt engineering", "vector database",
        "faiss", "embeddings"
    ]
}


def extract_skills(resume_text):
    """Extract technical skills using a controlled dictionary."""

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    text = resume_text.lower()
    extracted_skills = {}

    for category, skills in SKILL_DICTIONARY.items():
        matched_skills = []

        for skill in skills:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(skill.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text):
                matched_skills.append(skill)

        if matched_skills:
            extracted_skills[category] = matched_skills

    return extracted_skills


def get_all_skills(extracted_skills):
    """Return all extracted skills as a single list."""

    return [
        skill
        for skills in extracted_skills.values()
        for skill in skills
    ]
