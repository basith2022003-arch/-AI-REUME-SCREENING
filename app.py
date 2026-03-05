import streamlit as st
import os
from model import score_resume

st.set_page_config(page_title="AI Resume Screening Tool", layout="centered")

st.title("📄 AI Resume Screening Tool")

jd_text = st.text_area("Paste Job Description Here", height=250)
uploaded_files = st.file_uploader("Upload Resumes (PDF or DOCX)", type=["pdf", "docx"], accept_multiple_files=True)

if st.button("Score Resumes"):
    if uploaded_files and jd_text:
        scores = []

        for uploaded_file in uploaded_files:
            # Save each file temporarily with its original extension
            file_extension = os.path.splitext(uploaded_file.name)[1]
            temp_file_path = f"temp_{uploaded_file.name}"

            with open(temp_file_path, "wb") as f:
                f.write(uploaded_file.read())

            try:
                score = score_resume(temp_file_path, jd_text)
                scores.append((uploaded_file.name, score))
            except Exception as e:
                scores.append((uploaded_file.name, f"Error: {e}"))

        # Display the results
        st.subheader("📊 Resume Match Results")
        best_match = max(scores, key=lambda x: x[1] if isinstance(x[1], (int, float)) else -1)

        for name, score in scores:
            if score == best_match[1]:
                st.success(f"🌟 {name} — Best Match: {score}%")
            else:
                st.info(f"{name} — Score: {score}%")
    else:
        st.warning("⚠️ Please upload at least one resume and paste the job description.")
