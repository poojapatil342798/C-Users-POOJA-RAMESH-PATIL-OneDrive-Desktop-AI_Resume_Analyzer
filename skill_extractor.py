
import csv
import re
from pathlib import Path

# Locate the skill dictionary
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "skill_dictionary.csv"


def load_skills():
    """Load technical skills from the CSV file."""

    if not CSV_PATH.is_file():
        raise FileNotFoundError(
            f"Skill dictionary not found: {CSV_PATH}"
        )

    skills = []

    with open(
        CSV_PATH,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            skill = row.get("Skill", "").strip()

            if skill:
                skills.append(skill)

    return skills


def extract_skills(text):
    """Identify technical skills in resume text."""

    text = text.lower()
    skill_list = load_skills()

    found_skills = []

    # Check longer skill names first
    skill_list.sort(key=len, reverse=True)

    for skill in skill_list:

        skill_lower = skill.lower()

        if skill_lower == "c":
            pattern = r"(?<![a-z0-9])c(?![a-z0-9+#])"
        else:
            escaped_skill = re.escape(skill_lower)
            escaped_skill = escaped_skill.replace(
                r"\ ", r"\s+"
            )

            pattern = (
                r"(?<![a-z0-9])"
                + escaped_skill
                + r"(?![a-z0-9])"
            )

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills
