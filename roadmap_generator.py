
LEARNING_RESOURCES = {
    "python": "Learn Python fundamentals, functions, OOP and data structures.",
    "sql": "Learn SQL queries, joins, grouping and database operations.",
    "excel": "Practice formulas, pivot tables and data analysis in Excel.",
    "pandas": "Learn DataFrames, data cleaning and data manipulation.",
    "power bi": "Learn dashboards, data modeling and Power BI visualizations.",
    "machine learning": "Study supervised learning, unsupervised learning and model evaluation.",
    "scikit-learn": "Practice preprocessing, model training and evaluation using Scikit-learn.",
    "fastapi": "Learn REST API development using FastAPI.",
    "docker": "Learn containers, images and Docker deployment.",
    "deep learning": "Study neural networks, backpropagation and deep learning models.",
    "llm": "Learn Large Language Models, prompting and transformer architecture.",
    "rag": "Study document retrieval, embeddings and Retrieval-Augmented Generation.",
    "api": "Learn API fundamentals, HTTP methods and integration.",
    "nlp": "Study text preprocessing, tokenization and natural language processing.",
    "transformers": "Learn transformer architecture and attention mechanisms.",
    "hugging face": "Practice using pretrained models and datasets from Hugging Face.",
    "opencv": "Learn image processing, image transformations and OpenCV.",
    "cnn": "Study convolutional neural networks and image classification.",
    "yolo": "Practice object detection using YOLO models."
}


def generate_learning_roadmap(missing_skills):
    """Generate learning recommendations for missing job skills."""

    roadmap = []

    for skill in missing_skills:
        skill = skill.lower().strip()

        recommendation = LEARNING_RESOURCES.get(
            skill,
            f"Study {skill} fundamentals and complete a practical project."
        )

        roadmap.append({
            "skill": skill,
            "recommendation": recommendation
        })

    return roadmap
