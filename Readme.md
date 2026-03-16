# 🤖 AI Resume ATS Analyzer

This project is a **Streamlit-based AI application** that analyzes resumes against job descriptions using Google’s Gemini model via LangChain. It simulates an **Applicant Tracking System (ATS)** to provide structured feedback, ATS scores, and improvement suggestions.

---

## 📂 Project Structure
- `app.py` → Main Streamlit application (your provided code).
- `.env` → Stores your API key securely.
- `requirements.txt` → Python dependencies.
- `README.md` → Documentation (this file).

---

## ⚙️ Installation

1. **Clone the repository** (or copy files into a folder):
   ```bash
   git clone <your-repo-url>
   cd <your-project-folder>
Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```
Install dependencies:

```bash
pip install -r requirements.txt
```
## 🔑 API Key Setup
Get a Google Generative AI API key.

Create a .env file in the project root:

```Code
GOOGLE_API_KEY=your_api_key_here
```
## 🚀 Running the App
Start the Streamlit server:

```bash
streamlit run app.py
```
Open the app in your browser (default: http://localhost:8501).

## 🖥️ Usage
Upload your resume (PDF or TXT).

Paste the job description.

Click Analyze Resume.

View:

Candidate info (name, email, phone)

Skills, qualifications, projects, experience

ATS score (0–100)

Matched vs missing skills

Decision (Apply / Do Not Apply)

Suggestions for improvement

## 📊 Example Workflow
Upload resume.pdf

Paste job description text

Click Analyze Resume

Get structured ATS analysis with actionable feedback

## 🛠️ Technologies Used
Streamlit → UI framework

LangChain → Prompt orchestration

Google Gemini (via langchain_google_genai) → AI model

Pydantic → Structured output validation

PyPDF → Resume text extraction

dotenv → Environment variable management

## ⚠️ Notes
Ensure your API key is valid and has access to Gemini models.

The ATS scoring is simplified and intended for demonstration, not production hiring decisions.

Works best with resumes in PDF text format (scanned images may not extract correctly).

