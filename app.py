
import json
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

from resume_parser import extract_resume_text
from text_cleaner import clean_resume_text
from skill_extractor import extract_skills, get_all_skills
from job_matcher import match_jobs, get_top_recommendations
from roadmap_generator import generate_learning_roadmap


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("📄 AI Resume Analyzer & Job Recommendation System")

st.caption(
    "Analyze your resume, discover matching job roles "
    "and identify skills to improve."
)

st.info(
    "Match scores are estimates based on resume text and "
    "job-related skills. They are not hiring decisions."
)


# --------------------------------------------------
# RESUME UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)


if uploaded_file is not None:

    if uploaded_file.size > 5 * 1024 * 1024:
        st.error("File size exceeds the 5 MB limit.")
        st.stop()

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Analyze Resume", type="primary"):

        try:
            file_extension = Path(uploaded_file.name).suffix.lower()

            temporary_path = Path(
                "temp_resume" + file_extension
            )

            try:
                temporary_path.write_bytes(
                    uploaded_file.getvalue()
                )

                raw_text = extract_resume_text(
                    temporary_path
                )

            finally:
                if temporary_path.exists():
                    temporary_path.unlink()

            if not raw_text.strip():
                st.error(
                    "No readable text found. "
                    "Please upload a text-based PDF or DOCX."
                )
                st.stop()

            # Clean extracted resume text
            cleaned_text = clean_resume_text(raw_text)

            # Extract technical skills
            extracted_skills = extract_skills(
                cleaned_text
            )

            all_skills = get_all_skills(
                extracted_skills
            )

            if not all_skills:
                st.warning(
                    "No recognized skills found. "
                    "Please check whether your resume contains "
                    "technical skills."
                )

            # Match resume with available job roles
            results = match_jobs(
                cleaned_text,
                extracted_skills
            )

            # Get top three recommendations
            top_results = get_top_recommendations(
                results,
                3
            )

            # Save results in session state
            st.session_state["analysis"] = {
                "filename": uploaded_file.name,
                "skills": extracted_skills,
                "all_skills": all_skills,
                "results": results,
                "cleaned_text": cleaned_text
            }

            st.success("Resume analysis completed!")

        except Exception as error:
            st.error(f"Analysis failed: {error}")


# --------------------------------------------------
# DISPLAY ANALYSIS RESULTS
# --------------------------------------------------

if "analysis" in st.session_state:

    analysis = st.session_state["analysis"]

    st.divider()

    st.header("📊 Resume Analysis Results")

    # --------------------------------------------------
    # SUMMARY METRICS
    # --------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Recognized Skills",
        len(analysis["all_skills"])
    )

    col2.metric(
        "Job Roles Analyzed",
        len(analysis["results"])
    )

    col3.metric(
        "Top Match",
        f"{analysis['results'][0]['match_score']:.2f}%"
    )

    # --------------------------------------------------
    # EXTRACTED SKILLS
    # --------------------------------------------------

    st.subheader("🧠 Extracted Skills")

    if analysis["skills"]:

        for category, skills in analysis["skills"].items():

            st.markdown(
                f"**{category.replace('_', ' ').title()}**"
            )

            st.write(", ".join(skills))

    else:
        st.write("No recognized skills available.")

    # --------------------------------------------------
    # TOP THREE JOB RECOMMENDATIONS
    # --------------------------------------------------

    st.divider()

    st.subheader("🏆 Top 3 Job Recommendations")

    top_results = get_top_recommendations(
        analysis["results"],
        3
    )

    recommendation_df = pd.DataFrame([
        {
            "Job Role": item["job_role"],
            "Match Score (%)": item["match_score"],
            "Skill Coverage (%)": item["skill_coverage"]
        }
        for item in top_results
    ])

    st.dataframe(
        recommendation_df,
        width="stretch"
    )

    # Match score visualization
    chart = px.bar(
        recommendation_df,
        x="Job Role",
        y="Match Score (%)",
        title="Top 3 Job Role Match Scores",
        text="Match Score (%)"
    )

    st.plotly_chart(
        chart,
        width="stretch"
    )

    # --------------------------------------------------
    # TARGET JOB ROLE ANALYSIS
    # --------------------------------------------------

    st.divider()

    st.subheader("🎯 Target Job Role Analysis")

    role_names = [
        item["job_role"]
        for item in analysis["results"]
    ]

    selected_role = st.selectbox(
        "Select a target job role",
        role_names
    )

    selected_result = next(
        item
        for item in analysis["results"]
        if item["job_role"] == selected_role
    )

    st.metric(
        "Target Role Match Score",
        f"{selected_result['match_score']:.2f}%"
    )

    col1, col2 = st.columns(2)

    # Matched skills
    with col1:

        st.markdown("**✅ Matched Skills**")

        if selected_result["matched_skills"]:

            for skill in selected_result["matched_skills"]:
                st.write(f"- {skill}")

        else:
            st.write("No matching skills found.")

    # Missing skills
    with col2:

        st.markdown("**📌 Missing Skills**")

        if selected_result["missing_skills"]:

            for skill in selected_result["missing_skills"]:
                st.write(f"- {skill}")

        else:
            st.write("No missing skills found.")

    # --------------------------------------------------
    # PERSONALIZED LEARNING ROADMAP
    # --------------------------------------------------

    st.divider()

    st.subheader("📚 Personalized Learning Roadmap")

    roadmap = generate_learning_roadmap(
        selected_result["missing_skills"]
    )

    if roadmap:

        for index, item in enumerate(
            roadmap,
            start=1
        ):

            with st.expander(
                f"{index}. {item['skill'].title()}"
            ):

                st.write(
                    item["recommendation"]
                )

    else:

        st.success(
            "All required skills are recognized in your resume!"
        )

    # --------------------------------------------------
    # DOWNLOAD ANALYSIS REPORT
    # --------------------------------------------------

    st.divider()

    st.subheader("⬇️ Download Analysis Report")

    report = {
        "resume_filename": analysis["filename"],
        "recognized_skills": analysis["skills"],
        "job_recommendations": analysis["results"],
        "selected_target_role": selected_role,
        "learning_roadmap": roadmap,
        "disclaimer": (
            "Match scores are estimates and should not be "
            "used as automatic hiring decisions."
        )
    }

    report_json = json.dumps(
        report,
        indent=4
    )

    st.download_button(
        label="Download Analysis Report (JSON)",
        data=report_json,
        file_name="resume_analysis_report.json",
        mime="application/json"
    )

    # --------------------------------------------------
    # PRIVACY INFORMATION
    # --------------------------------------------------

    st.caption(
        "Your uploaded resume is processed temporarily. "
        "The temporary file is deleted after extraction."
    )
