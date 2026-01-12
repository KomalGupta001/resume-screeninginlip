import streamlit as st
from resume_parser import extract_text_from_pdf
from ranker import rank_resumes

st.set_page_config(page_title="Resume Screening App")

st.title("📄 Resume Screening App (NLP)")

job_description = st.text_area("Paste Job Description")

uploaded_files = st.file_uploader(
    "Upload Resumes (PDF)", 
    type=["pdf"], 
    accept_multiple_files=True
)

if st.button("Rank Resumes"):
    if uploaded_files and job_description:
        resumes_text = []
        resume_names = []

        for file in uploaded_files:
            text = extract_text_from_pdf(file)
            resumes_text.append(text)
            resume_names.append(file.name)

        scores = rank_resumes(resumes_text, job_description)

        results = list(zip(resume_names, scores))
        results.sort(key=lambda x: x[1], reverse=True)

        st.subheader("📊 Ranked Resumes")
        for name, score in results:
            st.write(f"**{name}** → Match Score: {round(score*100,2)}%")
    else:
        st.warning("Please upload resumes and enter job description")
