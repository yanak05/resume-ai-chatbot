import os
from io import BytesIO

import streamlit as st
from PyPDF2 import PdfReader
from dotenv import load_dotenv
from google import genai

# ---------------------------
# Load environment variables
# ---------------------------
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("GEMINI_API_KEY not found. Please add it to your .env file.")
    st.stop()

# Create Gemini client
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash"

# ---------------------------
# Page config
# ---------------------------
st.set_page_config(page_title="Resume Internship Recommender", page_icon="💼", layout="wide")
st.title("💼 AI Internship Role Recommender")
st.write("Upload your resume and get suggested job/internship roles based on your experience.")

# ---------------------------
# Helpers
# ---------------------------
def extract_text_from_pdf(uploaded_file) -> str:
    """Extract text from an uploaded PDF file."""
    pdf_bytes = BytesIO(uploaded_file.read())
    reader = PdfReader(pdf_bytes)

    pages_text = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages_text.append(text)

    return "\n".join(pages_text).strip()


def build_initial_prompt(resume_text: str) -> str:
    """Prompt for initial resume analysis."""
    return f"""
You are a career assistant helping a student understand which jobs or internships fit their background.

Analyze the resume below and provide:

1. Top 5 best-fit job or internship roles
2. A short explanation for why each role matches the resume
3. The top technical and professional strengths found in the resume
4. 3 missing skills, tools, or experiences the candidate could improve
5. A short final recommendation on what kinds of roles they should prioritize

Important rules:
- Only use information explicitly written in the resume.
- Do not invent experience, skills, certifications, or projects.
- Focus on realistic entry-level, student, or internship opportunities.
- Be encouraging but honest.
- Format your answer clearly with headings and bullet points.

Resume:
{resume_text}
"""


def build_followup_prompt(resume_text: str, user_question: str) -> str:
    """Prompt for follow-up chat questions."""
    return f"""
You are a career assistant answering questions about a user's resume.

Use ONLY the information in the resume below.
Do not invent skills or experiences.
If the answer cannot be determined from the resume, say so clearly.

Resume:
{resume_text}

User question:
{user_question}
"""


def ask_gemini(prompt: str) -> str:
    """Send prompt to Gemini and return text response."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text if response.text else "No response generated."


# ---------------------------
# Session state
# ---------------------------
if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------
# Upload section
# ---------------------------
uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])

if uploaded_file is not None:
    if st.button("Analyze Resume"):
        with st.spinner("Reading your resume and generating recommendations..."):
            resume_text = extract_text_from_pdf(uploaded_file)

            if not resume_text:
                st.error("I could not extract text from that PDF. Try another file.")
                st.stop()

            st.session_state.resume_text = resume_text
            initial_prompt = build_initial_prompt(resume_text)
            analysis = ask_gemini(initial_prompt)

            st.session_state.messages = [
                {"role": "assistant", "content": analysis}
            ]
            st.session_state.analysis_done = True

# ---------------------------
# Main output
# ---------------------------
if st.session_state.analysis_done:
    st.subheader("Resume Analysis")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_question = st.chat_input("Ask a follow-up question about the resume...")

    if user_question:
        st.session_state.messages.append({"role": "user", "content": user_question})

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.spinner("Thinking..."):
            followup_prompt = build_followup_prompt(
                st.session_state.resume_text,
                user_question
            )
            answer = ask_gemini(followup_prompt)

        st.session_state.messages.append({"role": "assistant", "content": answer})

        with st.chat_message("assistant"):
            st.markdown(answer)