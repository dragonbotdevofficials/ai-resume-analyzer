import os
from pathlib import Path

from dotenv import load_dotenv
import google.generativeai as genai

# Load .env from project root
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume_with_ai(resume_text: str, job_description: str = "") -> str:
    """
    Analyze resume with or without a job description.
    """

    if job_description.strip():
        prompt = f"""
You are an expert ATS Resume Analyzer.

Compare the candidate's resume with the given Job Description.

Return your response in EXACTLY this format:

## Resume Summary
(Write 3-4 sentences)

## Job Match Score
(Give a score out of 100)

## Matching Skills
- Point 1
- Point 2
- Point 3

## Missing Skills
- Point 1
- Point 2
- Point 3

## Suggestions to Improve for this Job
- Point 1
- Point 2
- Point 3

Resume:
{resume_text}

Job Description:
{job_description}
"""
    else:
        prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the following resume.

Return your response in EXACTLY this format:

## Resume Summary
(Write 3-4 sentences)

## Top Strengths
- Point 1
- Point 2
- Point 3

## Missing Skills
- Point 1
- Point 2
- Point 3

## Suggestions for Improvement
- Point 1
- Point 2
- Point 3

Resume:
{resume_text}
"""

    response = model.generate_content(prompt)
    return response.text