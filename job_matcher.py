
import pandas as pd
from pathlib import Path

# Get the project folder location
BASE_DIR = Path(__file__).resolve().parent

# Get the CSV file location
CSV_PATH = BASE_DIR / "data" / "job_roles.csv"


def load_job_roles():
    """Load job roles from CSV file."""

    if not CSV_PATH.is_file():
        raise FileNotFoundError(
            f"Job roles CSV file not found: {CSV_PATH}"
        )

    return pd.read_csv(CSV_PATH)


def calculate_match(resume_skills, required_skills):

    resume_skills = [skill.lower() for skill in resume_skills]

    required_skills = [
        skill.strip().lower()
        for skill in required_skills.split(",")
    ]

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    match_score = (
        len(matched_skills) / len(required_skills) * 100
        if required_skills else 0
    )

    return {
        "match_score": round(match_score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }


def recommend_jobs(resume_skills):

    jobs = load_job_roles()
    recommendations = []

    for _, job in jobs.iterrows():

        result = calculate_match(
            resume_skills,
            job["Required_Skills"]
        )

        recommendations.append({
            "Job Role": job["Job_Role"],
            "Match Score": result["match_score"],
            "Matched Skills": result["matched_skills"],
            "Missing Skills": result["missing_skills"]
        })

    recommendations.sort(
        key=lambda x: x["Match Score"],
        reverse=True
    )

    return recommendations[:3]
