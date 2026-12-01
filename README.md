# AI Resume Analyzer and Job Recommendation System

## Project Overview
The AI Resume Analyzer is a Python-based web application that analyzes resumes, identifies technical skills, recommends suitable job roles, calculates resume match percentages, and generates personalized learning roadmaps.

## Features
- Upload PDF and DOCX resumes.
- Extract and clean resume text.
- Identify technical skills using keyword matching.
- Compare skills against five job roles.
- Recommend the top three suitable job roles.
- Calculate job match percentages.
- Identify matched and missing skills.
- Generate personalized learning roadmaps.
- Display results using an interactive Streamlit dashboard.
- Download resume analysis reports in PDF format.

## Technologies Used
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- PyPDF
- Python-docx
- ReportLab

## Job Roles
1. Data Analyst
2. Machine Learning Engineer
3. AI Engineer
4. NLP Engineer
5. Computer Vision Engineer

## Project Structure
```text
AI_Resume_Analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── report_generator.py
├── requirements.txt
├── README.md
│
└── data/
    ├── job_roles.csv
    └── skill_dictionary.csv
```

## Installation and Execution

1. Clone the repository:
   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Open the project folder.

3. Create a virtual environment:
   `python -m venv .venv`

4. Activate the environment on Windows:
   `.venv\Scripts\Activate.ps1`

5. Install dependencies:
   `pip install -r requirements.txt`

6. Run the application:
   `streamlit run app.py`

## How It Works
1. Upload a resume.
2. Extract resume text.
3. Clean and normalize the text.
4. Identify technical skills.
5. Compare skills with job-role requirements.
6. Calculate match scores.
7. Display top three job recommendations.
8. Show missing skills and learning roadmaps.
9. Download the analysis report as a PDF.

## Important Note
This application uses keyword-based skill matching. Match scores are estimates for learning and career guidance, not hiring decisions.

## Future Enhancements
- Improve skill detection using NLP.
- Add more job roles and skills.
- Integrate job vacancy search.
- Improve resume analysis accuracy.
- Deploy the application online.

## Author
B.E. Artificial Intelligence and Machine Learning Student