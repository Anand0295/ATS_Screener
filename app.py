"""ATS Resume Screener - Streamlit Application."""

from __future__ import annotations

import re
from collections import Counter

import pandas as pd
import streamlit as st

st.set_page_config(page_title="ATS Resume Screener", layout="wide")

STOP_WORDS = {
    "the", "and", "for", "with", "that", "this", "from", "have", "will",
    "are", "was", "were", "your", "you", "our", "into", "over", "such",
    "able", "about", "across", "more", "than", "their", "them", "been",
}


def extract_keywords(text: str) -> Counter:
    tokens = re.findall(r"[a-zA-Z0-9+#.]{2,}", text.lower())
    filtered = [t for t in tokens if t not in STOP_WORDS]
    return Counter(filtered)


with st.sidebar:
    st.header("ATS Screener")
    st.write("Compare a candidate resume against a target job description using keyword coverage and frequency weighting.")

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
        res_text = st.text_area(
            "Paste Resume Text",
            height=220,
            value=(
                "Machine Learning Engineer skilled in Python, pandas, numpy, scikit-learn, "
                "XGBoost, Streamlit, and SQL. Built and deployed end-to-end ML models on Streamlit Cloud."
            ),
        )

if st.button("Screen Resume", type="primary"):
    jd_counts = extract_keywords(jd_text)
    res_counts = extract_keywords(res_text)

    if not jd_counts:
        st.warning("Please enter a valid job description.")
    else:
        matched = [k for k in jd_counts if k in res_counts]
        missing = [k for k in jd_counts if k not in res_counts]
        score = round((len(matched) / len(jd_counts)) * 100.0, 1)

        m1, m2, m3 = st.columns(3)
        m1.metric("ATS Match Score", f"{score}%")
        m2.metric("Matched Keywords", f"{len(matched)} / {len(jd_counts)}")
        m3.metric("Missing Keywords", len(missing))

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
