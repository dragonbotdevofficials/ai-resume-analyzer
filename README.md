# 🤖 AI Resume Analyzer

An AI-powered Resume Analyzer built with **FastAPI**, **Python**, and **Google Gemini AI**.
The application analyzes PDF resumes, calculates a basic ATS score, extracts skills, and provides intelligent AI-generated feedback and job description matching.

---

## 🚀 Features

* 📄 Upload Resume (PDF)
* 🧠 AI-powered Resume Analysis using Google Gemini
* 📊 ATS Score Calculation
* 🛠️ Skill Extraction
* 🎯 Optional Job Description Matching
* 💡 Missing Skills Detection
* 📝 Resume Summary Generation
* 🎨 Clean Bootstrap-based Web Interface

---

## 🖼️ Tech Stack

* Python 3
* FastAPI
* Google Gemini API
* Jinja2 Templates
* Bootstrap 5
* PyPDF2
* HTML/CSS

---

## 📂 Project Structure

```
ai-resume-analyzer/
│
├── app/
│   ├── main.py
│   ├── gemini_client.py
│   ├── resume_parser.py
│   ├── skill_matcher.py
│   └── ats_score.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── uploads/
├── requirements.txt
├── README.md
└── .env (local only, not committed)
```

---

## ⚙️ Installation

```bash
git clone <repository-url>
cd ai-resume-analyzer

pip install -r requirements.txt

python -m uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000
```

---

## 🤖 AI Capabilities

The application uses Google Gemini to:

* Summarize resumes
* Detect strengths
* Identify missing skills
* Provide improvement suggestions
* Compare resumes with job descriptions
* Estimate a job match score

---

## 📌 Future Improvements

* Better ATS algorithm
* Resume keyword highlighting
* Export AI report as PDF
* User authentication
* Database support
* Deployment on cloud platforms

---

## 👨‍💻 Author

Built with Python, FastAPI, and Generative AI for portfolio and learning purposes.
