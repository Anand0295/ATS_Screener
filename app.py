"""ATS Resume Screener - PDF/TXT Upload + TF-IDF Cosine Similarity + Keyword Match."""

from __future__ import annotations

import re
from collections import Counter

import pandas as pd
import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="ATS Resume Screener", layout="wide")

STOP_WORDS = {
    "the", "and", "for", "with", "that", "this", "from", "have", "will",
    "are", "was", "were", "your", "you", "our", "into", "over", "such",
    "able", "about", "across", "more", "than", "their", "them", "been",
}


def extract_keywords(text: str) -> Counter:
    tokens = re.findall(r"[a-zA-Z0-9+#.]{2,}", text.lower())
    return Counter(t for t in tokens if t not in STOP_WORDS)


def read_resume_file(uploaded_file) -> str:
    if uploaded_file.name.lower().endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return uploaded_file.read().decode("utf-8", errors="ignore")


with st.sidebar:
    st.header("ATS Screener")
    st.write("Upload a PDF/TXT resume or paste text to compute both TF-IDF semantic similarity and exact keyword coverage.")

st.title("ATS Resume Screener")

col_jd, col_res = st.columns(2)
with col_jd:
    with st.container(border=True):
        st.subheader("Job Description")
        jd_text = st.text_area(
            "Paste Job Description",
            height=220,
            value=(
                "We are hiring a Python Machine Learning Engineer with experience in "
                "scikit-learn, pandas, numpy, Streamlit, SQL, Docker, and REST APIs. "
                "Strong communication and cloud deployment skills required."
            ),
        )
with col_res:
    with st.container(border=True):
        st.subheader("Candidate Resume")
        uploaded_res = st.file_uploader("Upload Resume (PDF or TXT)", type=["pdf", "txt"])
        default_res = (
            "Machine Learning Engineer skilled in Python, pandas, numpy, scikit-learn, "
            "XGBoost, Streamlit, and SQL. Built and deployed end-to-end ML models on Streamlit Cloud."
        )
        if uploaded_res is not None:
            default_res = read_resume_file(uploaded_res)
        res_text = st.text_area("Resume Text", value=default_res, height=160)

if st.button("Screen Resume", type="primary"):
    jd_counts = extract_keywords(jd_text)
    res_counts = extract_keywords(res_text)

    if not jd_counts or not res_text.strip():
        st.warning("Please provide both a job description and a resume.")
    else:
        matched = [k for k in jd_counts if k in res_counts]
        missing = [k for k in jd_counts if k not in res_counts]
        kw_score = round((len(matched) / len(jd_counts)) * 100.0, 1)

        vec = TfidfVectorizer(stop_words="english")
        tfidf = vec.fit_transform([jd_text, res_text])
        cos_score = round(float(cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]) * 100.0, 1)

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("TF-IDF Similarity", f"{cos_score}%")
        m2.metric("Keyword Coverage", f"{kw_score}%")
        m3.metric("Matched Keywords", f"{len(matched)} / {len(jd_counts)}")
        m4.metric("Missing Keywords", len(missing))

        c1, c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                st.subheader("Matched Keywords")
                st.write(", ".join(sorted(matched)) if matched else "None")
        with c2:
            with st.container(border=True):
                st.subheader("Missing Keywords")
                st.write(", ".join(sorted(missing)) if missing else "None")

        rows = [
            {"Keyword": k, "JD Count": jd_counts[k], "Resume Count": res_counts.get(k, 0), "Status": "Matched" if k in res_counts else "Missing"}
            for k in sorted(jd_counts, key=jd_counts.get, reverse=True)
        ]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
