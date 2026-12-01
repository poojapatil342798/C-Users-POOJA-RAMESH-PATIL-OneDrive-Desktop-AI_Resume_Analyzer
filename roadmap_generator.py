
def generate_roadmap(missing_skills):
    """Generate a learning roadmap for missing skills."""

    learning_resources = {
        "python": "Learn Python basics, functions, and OOP.",
        "java": "Learn Java programming and object-oriented concepts.",
        "sql": "Learn SQL queries, joins, and database management.",
        "excel": "Learn Excel formulas, charts, and data analysis.",
        "pandas": "Learn data manipulation using Pandas.",
        "numpy": "Learn arrays and numerical computing using NumPy.",
        "power bi": "Learn Power BI dashboards and data visualization.",
        "machine learning": "Learn supervised and unsupervised machine learning.",
        "scikit-learn": "Practice ML models using Scikit-learn.",
        "deep learning": "Learn neural networks and deep learning concepts.",
        "tensorflow": "Learn model development using TensorFlow.",
        "pytorch": "Learn deep learning using PyTorch.",
        "artificial intelligence": "Study AI fundamentals and intelligent systems.",
        "nlp": "Learn text processing and Natural Language Processing.",
        "natural language processing": "Study tokenization, text classification, and NLP.",
        "fastapi": "Learn how to build APIs using FastAPI.",
        "computer vision": "Study image processing and computer vision concepts.",
        "opencv": "Practice image processing using OpenCV."
    }

    roadmap = []

    for skill in missing_skills:

        skill_lower = skill.lower()

        resource = learning_resources.get(
            skill_lower,
            f"Study the fundamentals and practice {skill} with small projects."
        )

        roadmap.append({
            "Skill": skill,
            "Learning Plan": resource
        })

    return roadmap
