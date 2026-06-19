def calculate_ats_score(skills_found):
    """
    Improved ATS scoring based on weighted skills.
    """

    weights = {
        "python": 15,
        "fastapi": 12,
        "django": 12,
        "flask": 10,
        "sql": 10,
        "mysql": 8,
        "postgresql": 8,
        "mongodb": 8,
        "git": 8,
        "github": 5,
        "docker": 8,
        "aws": 8,
        "azure": 8,
        "api": 6,
        "rest api": 8,
        "ai": 10,
        "artificial intelligence": 10,
        "machine learning": 10,
        "pandas": 5,
        "numpy": 5,
        "javascript": 5,
        "react": 5,
        "html": 3,
        "css": 3,
        "linux": 5,
    }

    score = 0

    for skill in skills_found:
        score += weights.get(skill, 2)

    score = min(score, 100)

    if score >= 85:
        verdict = "Excellent"
    elif score >= 70:
        verdict = "Very Good"
    elif score >= 50:
        verdict = "Good"
    elif score >= 30:
        verdict = "Average"
    else:
        verdict = "Needs Improvement"

    return {
        "ats_score": score,
        "verdict": verdict,
    }