# AI Resume Matcher

A lightweight NLP web application built with Python and Streamlit that compares a candidate's PDF resume against a job description to compute a TF-IDF cosine similarity score and highlight matched or missing technical skills.

**Live Demo:** [Try AI Resume Matcher](https://ai-resume-matcher-npknhf8oxcvynhbticn6cd.streamlit.app/)

## Key Features
- Extracts text directly from uploaded PDF resumes using `PyPDF`.
- Computes a match percentage using `TF-IDF` vectorization and cosine similarity.
- Identifies matched and missing technical skills to support ATS resume optimization.

## Tech Stack
- **Python**
- **Streamlit** (Interactive Web UI)
- **Scikit-Learn** (TF-IDF Vectorizer & Cosine Similarity)
- **PyPDF** (PDF Text Extraction)

## How to Run Locally

```bash
git clone [https://github.com/webgitnew/ai-resume-matcher.git](https://github.com/webgitnew/ai-resume-matcher.git)
cd ai-resume-matcher/ai-resume-matcher
pip install -r requirements.txt
streamlit run app.py
