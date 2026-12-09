
import streamlit as st
import pandas as pd
import plotly.express as px

from pypdf import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# SKILLS DATABASE
# -----------------------------

SKILLS = [
    "python", "java", "c++", "javascript",
    "html", "css", "sql", "react",
    "machine learning", "deep learning",
    "artificial intelligence", "data analysis",
    "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "streamlit",
    "git", "github", "aws", "azure",
    "docker", "kubernetes", "excel",
    "communication", "leadership",
    "problem solving", "project management",
    "statistics", "data visualization",
    "natural language processing"
]


# -----------------------------
# RESUME TEXT EXTRACTION
# -----------------------------

def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    elif file_name.endswith(".docx"):
        document = Document(uploaded_file)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    else:
        return ""


# -----------------------------
# SKILL DETECTION
# -----------------------------

def find_skills(text):

    text = text.lower()
    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return found


# -----------------------------
# RESUME MATCH SCORE
# -----------------------------

def calculate_match(resume_text, job_description):

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(similarity * 100, 2)


# -----------------------------
# APPLICATION HEADER
# -----------------------------

st.title("📄 AI Resume Analyzer")

st.write(
    "Analyze your resume, compare it with job descriptions, "
    "and discover skills you can improve."
)

st.divider()


# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    ["Resume Analyzer", "About Project"]
)


# -----------------------------
# RESUME ANALYZER PAGE
# -----------------------------

if page == "Resume Analyzer":

    st.header("Analyze Your Resume")

    col1, col2 = st.columns(2)

    with col1:
        uploaded_file = st.file_uploader(
            "Upload your resume",
            type=["pdf", "docx"]
        )

    with col2:
        st.write("Supported formats")
        st.info("PDF and DOCX")

    job_description = st.text_area(
        "Paste the job description",
        height=220,
        placeholder="Paste the job requirements here..."
    )

    analyze = st.button(
        "Analyze Resume",
        type="primary",
        use_container_width=True
    )

    if analyze:

        if uploaded_file is None:
            st.error("Please upload your resume.")

        elif not job_description.strip():
            st.error("Please enter a job description.")

        else:

            try:

                resume_text = extract_resume_text(uploaded_file)

                if len(resume_text.strip()) < 30:
                    st.error(
                        "Could not extract enough text. "
                        "Please upload a text-based PDF or DOCX."
                    )

                else:

                    match_score = calculate_match(
                        resume_text,
                        job_description
                    )

                    resume_skills = find_skills(resume_text)

                    job_skills = find_skills(job_description)

                    matched_skills = [
                        skill for skill in job_skills
                        if skill in resume_skills
                    ]

                    missing_skills = [
                        skill for skill in job_skills
                        if skill not in resume_skills
                    ]

                    st.session_state["results"] = {
                        "score": match_score,
                        "resume_skills": resume_skills,
                        "job_skills": job_skills,
                        "matched": matched_skills,
                        "missing": missing_skills
                    }

            except Exception as error:
                st.error(f"Analysis failed: {error}")


    # -----------------------------
    # DISPLAY RESULTS
    # -----------------------------

    if "results" in st.session_state:

        results = st.session_state["results"]

        st.divider()
        st.header("📊 Analysis Results")

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Resume Match Score",
            f"{results['score']}%"
        )

        metric2.metric(
            "Matched Skills",
            len(results["matched"])
        )

        metric3.metric(
            "Missing Skills",
            len(results["missing"])
        )

        st.subheader("Resume Match Visualization")

        chart_data = pd.DataFrame({
            "Category": ["Matched", "Missing"],
            "Skills": [
                len(results["matched"]),
                len(results["missing"])
            ]
        })

        if results["job_skills"]:
            fig = px.pie(
                chart_data,
                names="Category",
                values="Skills",
                hole=0.5,
                title="Job Skills Coverage"
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No recognized skills were found in the job description.")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Skills")

            if results["matched"]:
                for skill in results["matched"]:
                    st.success(skill.title())
            else:
                st.write("No matching skills detected.")

        with col2:
            st.subheader("📌 Skills to Develop")

            if results["missing"]:
                for skill in results["missing"]:
                    st.warning(skill.title())
            else:
                st.success("All recognized job skills were matched!")

        st.subheader("Detected Resume Skills")

        if results["resume_skills"]:
            st.write(
                ", ".join(
                    skill.title()
                    for skill in results["resume_skills"]
                )
            )
        else:
            st.write("No skills from our current skills list were detected.")

        st.caption(
            "The match score uses TF-IDF text similarity. "
            "It is an estimate, not a hiring probability or "
            "a professional assessment."
        )


# -----------------------------
# ABOUT PAGE
# -----------------------------

elif page == "About Project":

    st.header("About AI Resume Analyzer")

    st.write("""
    This project is designed to help job seekers understand
    how their resumes compare with job descriptions.

    Features include:

    - PDF and DOCX resume uploads
    - Automatic resume text extraction
    - Skill identification
    - Job description comparison
    - TF-IDF similarity scoring
    - Missing skill identification
    - Interactive visualizations
    """)

    st.subheader("Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Pandas
    - Plotly
    - Scikit-learn
    - PyPDF
    - Python-docx
    """)

    st.info(
        "Developed as an independent Computer Science portfolio project."
    )
