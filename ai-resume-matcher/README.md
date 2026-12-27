# AI Resume Matcher

A lightweight NLP web application built with Python and Streamlit that compares a candidate's PDF resume against a job description to compute a TF-IDF cosine similarity score and highlight matched or missing technical skills.

## Tech Stack
- **Python**
- **Streamlit** (Interactive Web UI)
- **Scikit-Learn** (TF-IDF Vectorizer & Cosine Similarity)
- **PyPDF** (PDF Text Extraction)

## How to Run Locally
```bash
git clone [https://github.com/YOUR_USERNAME/ai-resume-matcher.git](https://github.com/YOUR_USERNAME/ai-resume-matcher.git)
cd ai-resume-matcher
pip install -r requirements.txt
streamlit run app.py