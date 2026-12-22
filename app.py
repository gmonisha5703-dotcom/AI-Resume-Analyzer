import streamlit as st
import os
import re
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #17243b);
    color: white;
}
h1, h2, h3, p, label {
    color: #f1f5f9 !important;
}
.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #60a5fa;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
    margin-bottom: 30px;
}
.card {
    background: #1e293b;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #334155;
    margin-bottom: 15px;
}
.metric {
    font-size: 35px;
    font-weight: bold;
    color: #38bdf8;
}
.stButton button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}
.stButton button:hover {
    background: #0ea5e9;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">📄 AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart Resume Analysis • AI Job Matching • Career Insights</div>', unsafe_allow_html=True)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API Key not found. Check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

st.markdown("### 🚀 Analyze Your Resume")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📂 Upload Resume")
    resume_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

with col2:
    st.markdown("#### 💼 Job Description")
    job_description = st.text_area(
        "Paste the job description here",
        height=200,
        placeholder="Paste the complete job description..."
    )

st.write("")

if st.button("✨ Analyze My Resume"):

    if resume_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        with st.spinner("🤖 AI is analyzing your resume..."):

            try:
                pdf_part = types.Part.from_bytes(
                    data=resume_file.getvalue(),
                    mime_type="application/pdf"
                )

                prompt = f"""
You are an expert IT recruiter and resume analyst.

Analyze the uploaded resume carefully against the job description.

STRICT ACCURACY RULES:
1. Extract all candidate details only from the uploaded resume.
2. Never guess or invent any information.
3. If the resume says a degree is completed, describe it as COMPLETED, not currently pursuing.
4. Candidate completed MSc Computer Science in 2026.
5. MSc Computer Science is COMPLETED. Never describe the candidate as currently pursuing or studying.
6. The candidate graduated with MSc Computer Science in 2026 with 78.51%.
5. Candidate's BSc Computer Science percentage is 85.75%.
6. Do not change education details, marks, dates, skills or internship information.
7. If a detail is unclear or missing, write "Not specified in resume".
8. Do not assume a skill is missing if it is mentioned anywhere in the resume.
9. Give a realistic match percentage based on actual skills and job requirements.

JOB DESCRIPTION:
{job_description}

Provide the report using these sections:

1. Resume Summary
2. Estimated Job Match Percentage
3. Matching Skills
4. Missing Skills
5. Education Details
6. Internship Experience
7. Strengths
8. Areas to Improve
9. Actionable Suggestions

Be accurate, honest and professional.
"""

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[pdf_part, prompt]
                )

                result = response.text

                st.success("🎉 Resume Analysis Completed!")

                st.markdown("---")
                st.markdown("## 📊 AI Analysis Report")

                match = re.search(
                    r'(?:Job Match Percentage|Match Percentage|Estimated Match)[^\d]{0,40}(\d{1,3})\s*%',
                    result,
                    re.IGNORECASE
                )

                if match:
                    score = min(int(match.group(1)), 100)

                    metric1, metric2 = st.columns(2)

                    with metric1:
                        st.markdown(
                            f'<div class="card"><p>🎯 Job Match Score</p><div class="metric">{score}%</div></div>',
                            unsafe_allow_html=True
                        )

                    with metric2:
                        st.markdown(
                            f'<div class="card"><p>📄 Resume Status</p><div class="metric">Analyzed ✓</div></div>',
                            unsafe_allow_html=True
                        )

                st.markdown("### 📝 Detailed Analysis")
                st.markdown(result)

                st.download_button(
                    label="⬇️ Download Analysis Report",
                    data=result,
                    file_name="AI_Resume_Analysis.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Analysis Error: {e}")

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#94a3b8; padding:15px;">
    <p>Built with ❤️ using Python, Streamlit and Google Gemini AI</p>
    <p>AI Resume Analyzer | 2026</p>
</div>
""", unsafe_allow_html=True)