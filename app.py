
import streamlit as st
import plotly.express as px

from resume_parser import extract_resume_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import recommend_jobs
from roadmap_generator import generate_roadmap
from report_generator import generate_pdf_report


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------------------------
# APPLICATION TITLE
# ---------------------------------

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume to analyze your skills, "
    "find suitable jobs, and get a personalized learning roadmap."
)

st.divider()


# ---------------------------------
# RESUME UPLOAD
# ---------------------------------

uploaded_file = st.file_uploader(
    "📤 Upload your Resume",
    type=["pdf", "docx"]
)


if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    try:

        # STEP 1: EXTRACT TEXT

        resume_text = extract_resume_text(uploaded_file)

        if resume_text.strip():

            st.subheader("📌 Extracted Resume Text")

            st.text_area(
                "Original Resume",
                resume_text,
                height=200
            )


            # STEP 2: CLEAN TEXT

            cleaned_text = clean_text(resume_text)

            st.subheader("✨ Cleaned Resume Text")

            st.text_area(
                "Cleaned Content",
                cleaned_text,
                height=200
            )


            # STEP 3: EXTRACT SKILLS

            skills = extract_skills(cleaned_text)

            st.subheader("🛠️ Technical Skills Identified")

            if skills:

                st.success(
                    f"Found {len(skills)} technical skills!"
                )

                st.write(", ".join(skills))


                # STEP 4: JOB RECOMMENDATIONS

                all_recommendations = recommend_jobs(skills)

                st.divider()

                # STEP 5: DASHBOARD

                st.subheader("📊 Resume Analysis Dashboard")

                best_job = all_recommendations[0]

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Technical Skills",
                        len(skills)
                    )

                with col2:
                    st.metric(
                        "Job Roles Analyzed",
                        len(all_recommendations)
                    )

                with col3:
                    st.metric(
                        "Best Match",
                        f"{best_job['Match Score']}%"
                    )

                st.info(
                    f"Your strongest matching role is: "
                    f"{best_job['Job Role']}"
                )


                # STEP 6: MATCH SCORE CHART

                st.subheader("📈 Job Match Comparison")

                chart_data = {
                    "Job Role": [
                        job["Job Role"]
                        for job in all_recommendations
                    ],
                    "Match Score": [
                        job["Match Score"]
                        for job in all_recommendations
                    ]
                }

                fig = px.bar(
                    chart_data,
                    x="Job Role",
                    y="Match Score",
                    color="Match Score",
                    title="Resume Match Percentage by Job Role",
                    range_y=[0, 100],
                    text="Match Score"
                )

                fig.update_layout(
                    xaxis_title="Job Role",
                    yaxis_title="Match Percentage",
                    showlegend=False
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )


                # STEP 7: TOP 3 JOB RECOMMENDATIONS

                st.divider()

                st.subheader("🎯 Top 3 Job Recommendations")

                for index, job in enumerate(
                    all_recommendations,
                    start=1
                ):

                    with st.expander(
                        f"{index}. {job['Job Role']} - "
                        f"{job['Match Score']}%"
                    ):

                        st.write("**Match Score**")

                        st.progress(
                            int(job["Match Score"])
                        )

                        st.write("**Matched Skills:**")

                        if job["Matched Skills"]:
                            st.write(
                                ", ".join(job["Matched Skills"])
                            )
                        else:
                            st.write("No matching skills found.")

                        st.write("**Missing Skills:**")

                        if job["Missing Skills"]:
                            st.write(
                                ", ".join(job["Missing Skills"])
                            )
                        else:
                            st.success("No missing skills!")


                        # STEP 8: LEARNING ROADMAP

                        st.subheader("📚 Learning Roadmap")

                        roadmap = generate_roadmap(
                            job["Missing Skills"]
                        )

                        if roadmap:

                            for step, item in enumerate(
                                roadmap,
                                start=1
                            ):

                                st.write(
                                    f"**Step {step}: "
                                    f"{item['Skill'].title()}**"
                                )

                                st.write(
                                    item["Learning Plan"]
                                )

                        else:

                            st.success(
                                "You have all the required "
                                "skills for this role!"
                            )


                # STEP 9: PDF REPORT DOWNLOAD

                st.divider()

                st.subheader("📥 Download Your Resume Analysis")

                pdf_report = generate_pdf_report(
                    skills,
                    all_recommendations
                )

                st.download_button(
                    label="📄 Download Analysis Report (PDF)",
                    data=pdf_report,
                    file_name="AI_Resume_Analysis_Report.pdf",
                    mime="application/pdf"
                )


            else:

                st.warning(
                    "No matching technical skills found. "
                    "Try uploading another resume."
                )


        else:

            st.warning(
                "No readable text found in this resume."
            )


    except Exception as e:

        st.error(f"Error: {e}")


else:

    st.info(
        "Please upload a PDF or DOCX resume to begin analysis."
    )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "AI Resume Analyzer | Resume Analysis and Job Recommendation System"
)
