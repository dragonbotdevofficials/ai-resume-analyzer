COMMON_SKILLS = [
    "python",
    "fastapi",
    "flask",
    "django",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "git",
    "github",
    "docker",
    "aws",
    "azure",
    "rest api",
    "api",
    "machine learning",
    "artificial intelligence",
    "ai",
    "pandas",
    "numpy",
    "javascript",
    "html",
    "css",
    "react",
    "linux"
]


def extract_skills(text: str):
    """
    Returns a sorted list of detected skills from resume text.
    """
    text = text.lower()

    found_skills = []

    for skill in COMMON_SKILLS:
        if skill in text:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))