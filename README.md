# ATS Resume Screener - PDF/TXT & TF-IDF Matcher

## About Project

ATS Resume Screener evaluates candidate resumes against target job descriptions using both **TF-IDF cosine similarity** (`scikit-learn`) and exact keyword frequency coverage.

Users can upload PDF or TXT resumes (`pypdf`) or paste text directly to inspect match scores, matched keywords, and missing skill gaps.

## Key Features

- **jd_text:** Target job description text defining required skills and responsibilities.
- **resume_text:** Extracted text from uploaded PDF/TXT resume or pasted content.
- **tfidf_similarity:** Cosine similarity score between vectorized job description and resume.
- **keyword_coverage:** Percentage of job description keywords present in the resume.

## Potential Applications

- Automated resume pre-screening and candidate-role alignment scoring.
- Applicant self-assessment to identify missing job-description keywords.

## Learning Objectives

- Extract text from PDF documents cleanly in Python using `pypdf`.
- Combine TF-IDF vectorization with keyword frequency tables in Streamlit.

## Project Characteristics

- **Input Formats:** PDF, TXT, and plain text
- **NLP Stack:** `scikit-learn` `TfidfVectorizer` + regex keyword extraction
- **Domain:** HR Tech, Natural Language Processing, and Document Analytics

This project is structured for reproducible exploration and clean deployment on Streamlit Community Cloud.

## Live App

[https://anand0295-ats-screener-app-tj0of1.streamlit.app/](https://anand0295-ats-screener-app-tj0of1.streamlit.app/)
