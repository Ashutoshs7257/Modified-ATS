import streamlit as st
import os
import PyPDF2 as pdf

from dotenv import load_dotenv
from google import genai

load_dotenv()

# Configure Gemini
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Gemini response
def get_gemini_response(prompt, resume_text, job_description):

    full_input = f"""
    {prompt}

    JOB DESCRIPTION:
    {job_description}

    RESUME:
    {resume_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=full_input
    )

    return response.text

# Extract text from PDF
def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)

    text = ""

    for page_num in range(len(reader.pages)):
        page = reader.pages[page_num]
        extracted_text = page.extract_text() or ""
        text += extracted_text + "\n"

    return text

input_prompt1 = """
You are an experienced technical recruiter specializing in fresher hiring and internships.
Evaluate the provided resume against the job description.
Consider roles in Data Science, Data Analytics, AI/ML, Generative AI, Python Development, Full Stack Development, Software Engineering, Data Engineering, Cloud, DevOps, MLOps and Cybersecurity.
Provide:
1. Match Score: Estimated compatibility percentage.
2. Strengths: Relevant skills, projects and qualifications.
3. Skill Gaps: Missing skills compared with job requirements.
4. Improvements: Skills and projects the candidate should develop.
5. Alternative Roles: Suggest 5 suitable internships or entry-level jobs based on existing skills.
6. Final Verdict: Strong, Moderate or Weak Match.
Focus on freshers and candidates with 0–2 years of experience.
Be honest, concise and practical. Prioritize hands-on projects and technical skills over professional experience. Never assume skills that are not mentioned in the resume.
"""

input_prompt2 = """
Act as an advanced ATS resume analyzer and technical recruiter.
Compare the candidate's resume with the provided job description and perform a detailed ATS evaluation.
Analyze:
1. ATS Match Score (0–100%).
2. Keyword Analysis: Matched, missing and partially matched keywords.
3. Technical Skills: Required vs available skills.
4. Project & Experience Relevance.
5. ATS Compatibility: Formatting, headings, readability and parsing issues.
6. Skill Gaps: Missing qualifications and technologies.
7. Improvements: Specific keywords and changes to improve ATS compatibility.

Focus on freshers and internship applicants (0–2 years). Give credit to academic projects and practical skills. Distinguish mandatory from preferred requirements. Never invent qualifications or inflate scores through keyword stuffing.
Provide an objective score with concise, actionable recommendations.
"""

## streamlit app
# Modern Streamlit UI

import streamlit as st

st.set_page_config(
    page_title="ATS Resume Expert",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Light and Dark Theme Support
st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: var(--background-color);
    color: var(--text-color);
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #172554, #2563eb);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 38px;
    font-weight: 800;
}

.hero p {
    color: #dbeafe !important;
    font-size: 16px;
}

/* Dashboard cards */
.card {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    padding: 24px;
    border-radius: 15px;
    border: 1px solid var(--border-color, rgba(128,128,128,0.25));
    margin-bottom: 18px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
}

.card h3 {
    color: var(--text-color) !important;
    font-size: 21px;
}

.card p {
    color: var(--text-color) !important;
    opacity: 0.8;
    line-height: 1.6;
}

/* Main headings */
.main h1,
.main h2,
.main h3 {
    color: var(--text-color);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: var(--text-color);
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #4f46e5);
    color: #ffffff !important;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 600;
    width: 100%;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #1d4ed8;
    color: #ffffff !important;
    transform: translateY(-2px);
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: var(--secondary-background-color);
    border: 2px dashed #64748b;
    border-radius: 12px;
    padding: 15px;
}

/* Text area */
.stTextArea textarea {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-radius: 10px;
}

/* Success and information messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)
# Sidebar
with st.sidebar:
    st.title("📄 ResumeAI")
    st.caption("Smart Career Assistant")

    st.divider()

    st.subheader("Navigation")

    page = st.radio(
        "Go to",
        ["Dashboard", "Resume Analysis", "About"]
    )

    st.divider()

    st.caption("AI-powered career insights")
    st.caption("Version 1.0")

analyze = False
match = False
uploaded_file = None
input_text = ""
# Dashboard
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>ATS Resume Analyzer</h1>
        <p>Optimize your resume. Discover opportunities.
        Improve your chances of getting shortlisted.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📄 Resume Analysis</h3>
            <p>Evaluate your resume against job requirements.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🎯 ATS Score</h3>
            <p>Understand your estimated job compatibility.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>🚀 Career Insights</h3>
            <p>Discover skill gaps and suitable job roles.</p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("How It Works")

    st.info("1. Upload your resume in PDF format.")

    st.info("2. Paste your target job description.")

    st.info("3. Generate your AI-powered resume analysis.")


# Resume Analysis
elif page == "Resume Analysis":

        st.markdown("""
        <div class="hero">
            <h1>Resume Analysis</h1>
            <p>Get detailed insights into your resume and job compatibility.</p>
        </div>
        """, unsafe_allow_html=True)

        left, right = st.columns([1, 1])

        with left:
            st.subheader("📄 Upload Resume")

            uploaded_file = st.file_uploader(
                "Choose your resume",
                type=["pdf"]
            )

            if uploaded_file:
                st.success("Resume uploaded successfully!")

        with right:
            st.subheader("💼 Job Description")

            input_text = st.text_area(
                "Paste job description",
                height=200,
                placeholder="Paste the job requirements here..."
            )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            analyze = st.button(
                "🔍 Analyze Resume",
                use_container_width=True
            )

            with col2:
                match = st.button(
                    "🎯 Check ATS Match",
                    use_container_width=True
                )

if analyze or match:

            if uploaded_file is None:
                st.warning("Please upload your resume.")

            elif not input_text.strip():
                st.warning("Please enter a job description.")

            else:
                try:
                    with st.spinner("AI is analyzing your resume..."):

                        resume_text = input_pdf_text(uploaded_file)

                        if not resume_text.strip():
                            st.error("No readable text found in PDF.")
                            st.stop()

                        if analyze:
                            response = get_gemini_response(
                                input_prompt1,
                                resume_text,
                                input_text
                            )

                            st.subheader("📊 Resume Evaluation")

                        else:
                            response = get_gemini_response(
                                input_prompt2,
                                resume_text,
                                input_text
                            )

                            st.subheader("🎯 ATS Match Analysis")

                        st.markdown(response)

                except Exception as e:
                    st.error(f"Error: {e}")


# About
elif page == "About":

    st.markdown("""
    <div class="hero">
        <h1>About ResumeAI</h1>
        <p>Your intelligent assistant for resume optimization.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### Features

    - AI-powered resume evaluation
    - Estimated ATS compatibility score
    - Technical skill gap analysis
    - Missing keyword identification
    - Fresher-friendly job recommendations

    ### Technology Stack

    - Python
    - Streamlit
    - Google Gemini API
    - PyPDF2
    """)