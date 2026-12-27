import re
import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Common technical skills list for matching and gap analysis
TECH_SKILLS = [
    "python", "java", "javascript", "typescript", "html", "css", "react", "next.js",
    "node.js", "express", "django", "fastapi", "sql", "mysql", "postgresql", "mongodb",
    "firebase", "git", "github", "docker", "aws", "azure", "linux", "rest api",
    "machine learning", "deep learning", "nlp", "tensorflow", "keras", "pytorch",
    "scikit-learn", "pandas", "numpy", "langchain", "rag", "transformers", "streamlit"
]


def extract_text_from_pdf(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "
    return text


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def calculate_similarity(resume_text: str, job_desc: str) -> float:
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_desc])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(float(score) * 100, 2)


def extract_skills(text: str) -> set:
    found = set()
    for skill in TECH_SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found.add(skill)
    return found


def format_skill(skill: str) -> str:
    return skill.upper() if len(skill) <= 3 else skill.title()


# Streamlit UI configuration
st.set_page_config(page_title="AI Resume Matcher", page_icon="📄", layout="centered")
st.title("📄 AI Resume Matcher")
st.write(
    "Upload a resume (PDF) and paste a job description to calculate a match score "
    "and identify matched or missing technical skills."
)

uploaded_resume = st.file_uploader("1. Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("2. Paste Job Description", height=200)

if st.button("Analyze Match 🚀", use_container_width=True):
    if not uploaded_resume or not job_description.strip():
        st.warning("Please upload a PDF resume and paste a job description first.")
    else:
        with st.spinner("Analyzing resume and job description..."):
            raw_resume = extract_text_from_pdf(uploaded_resume)
            cleaned_resume = clean_text(raw_resume)
            cleaned_jd = clean_text(job_description)

            match_score = calculate_similarity(cleaned_resume, cleaned_jd)
            resume_skills = extract_skills(cleaned_resume)
            jd_skills = extract_skills(cleaned_jd)

            matched_skills = sorted(resume_skills.intersection(jd_skills))
            missing_skills = sorted(jd_skills.difference(resume_skills))

        st.divider()
        st.subheader(f"Match Score: {match_score}%")
        st.progress(min(int(match_score), 100))

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### ✅ Matched Skills")
            if matched_skills:
                st.write(", ".join(format_skill(s) for s in matched_skills))
            else:
                st.info("No overlapping skills found from the predefined list.")

        with col2:
            st.markdown("### ⚠️ Missing Skills")
            if missing_skills:
                st.write(", ".join(format_skill(s) for s in missing_skills))
            else:
                st.success("Great! Your resume covers all technical skills listed in the job description.")