from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

import os
import shutil

from app.resume_parser import extract_text_from_pdf
from app.skill_matcher import extract_skills
from app.ats_score import calculate_ats_score
from app.gemini_client import analyze_resume_with_ai

app = FastAPI(
    title="AI Resume Analyzer",
    description="Resume Parsing and ATS Score API",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/analyze-resume/")
async def analyze_resume(
    request: Request,
    file: UploadFile = File(...),
    job_description: str = Form("")
):
    # Save uploaded PDF
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    resume_text = extract_text_from_pdf(file_path)

    # Extract skills
    skills = extract_skills(resume_text)

    # ATS Score
    ats_result = calculate_ats_score(skills)

    # AI Analysis
    ai_analysis = analyze_resume_with_ai(
        resume_text=resume_text,
        job_description=job_description
    )

    return templates.TemplateResponse(
    request=request,
    name="result.html",
    context={
        "filename": file.filename,
        "skills_detected": skills,
        "ats_score": ats_result["ats_score"],
        "verdict": ats_result["verdict"],
        "ai_analysis": ai_analysis
    }
)