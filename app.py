import streamlit as st
from typing import List
from pydantic import BaseModel, Field
from pypdf import PdfReader
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate



# ----------------------------
# API KEY
# ----------------------------

load_dotenv()


# ----------------------------
# LOAD MODEL
# ----------------------------

model = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0
)


# ----------------------------
# STRUCTURED OUTPUT
# ----------------------------

class ATSResult(BaseModel):
    name: str = Field(description="candidate name")
    email: str = Field(description="candidate email")
    phone: str = Field(description="candidate phone number")

    skills: List[str] = Field(description="skills extracted from resume")

    qualifications: List[str] = Field(description="education or certifications")

    projects: List[str] = Field(description="projects mentioned")

    experience: List[str] = Field(description="work experience")

    ats_score: int = Field(description="ATS score between 0-100")

    matched_skills: List[str] = Field(description="skills matching job description")

    missing_skills: List[str] = Field(description="skills required but missing")

    decision: str = Field(description="Apply or Do Not Apply")

    suggestions: List[str] = Field(description="suggestions to improve resume")


structured_model = model.with_structured_output(ATSResult)


# ----------------------------
# PROMPT TEMPLATE
# ----------------------------

template = """
You are an ATS (Applicant Tracking System).

Analyze the resume and compare it with the job description.

Tasks:

1 Extract:
- name
- email
- phone
- skills
- qualifications
- projects
- experience

2 Extract required skills from the job description.

3 Compare resume skills with job description skills.

4 Determine:
- matched_skills
- missing_skills

5 Calculate ATS score:
(number of matched skills / total required skills) * 100

6 Decision rule:
If many important skills missing → "Do Not Apply"
Otherwise → "Apply"

7 Provide suggestions to improve the resume based on missing skills.

Resume:
{resume}

Job Description:
{jd}
"""

prompt = ChatPromptTemplate.from_template(template)


# ----------------------------
# READ PDF
# ----------------------------

def read_pdf(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


# ----------------------------
# STREAMLIT UI
# ----------------------------

st.title("🤖 AI Resume ATS Analyzer")

st.write("Upload your resume and paste the job description to check ATS score.")


uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "txt"])

jd = st.text_area("Paste Job Description")


if uploaded_file and jd:

    if uploaded_file.type == "application/pdf":
        resume_text = read_pdf(uploaded_file)
    else:
        resume_text = uploaded_file.read().decode()

    if st.button("Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            messages = prompt.format_messages(
                resume=resume_text,
                jd=jd
            )

            result = structured_model.invoke(messages)

        st.success("Analysis Complete")


        # ----------------------------
        # BASIC INFO
        # ----------------------------

        st.subheader("👤 Candidate Information")

        st.write("Name:", result.name)
        st.write("Email:", result.email)
        st.write("Phone:", result.phone)


        # ----------------------------
        # SKILLS
        # ----------------------------

        st.subheader("🧠 Skills")

        for skill in result.skills:
            st.write("✔", skill)


        # ----------------------------
        # QUALIFICATIONS
        # ----------------------------

        st.subheader("🎓 Qualifications")

        for q in result.qualifications:
            st.write("•", q)


        # ----------------------------
        # PROJECTS
        # ----------------------------

        st.subheader("💻 Projects")

        for p in result.projects:
            st.write("•", p)


        # ----------------------------
        # EXPERIENCE
        # ----------------------------

        st.subheader("🏢 Experience")

        for e in result.experience:
            st.write("•", e)


        # ----------------------------
        # ATS SCORE
        # ----------------------------

        st.subheader("📊 ATS Score")

        st.metric("Score", f"{result.ats_score}%")


        # ----------------------------
        # MATCHED SKILLS
        # ----------------------------

        st.subheader("✅ Matched Skills")

        for skill in result.matched_skills:
            st.write("✔", skill)


        # ----------------------------
        # MISSING SKILLS
        # ----------------------------

        st.subheader("❌ Missing Skills")

        for skill in result.missing_skills:
            st.write("✘", skill)


        # ----------------------------
        # DECISION
        # ----------------------------

        st.subheader("📢 Decision")

        if result.decision.lower() == "apply":
            st.success("✅ APPLY")
        else:
            st.error("❌ DO NOT APPLY")


        # ----------------------------
        # SUGGESTIONS
        # ----------------------------

        st.subheader("🚀 Resume Improvement Suggestions")

        for s in result.suggestions:
            st.write("•", s)