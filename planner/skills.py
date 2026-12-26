SKILLS = [
    "python", "java", "c", "c++", "django", "html", "css", "javascript",
    "sql", "mysql", "machine learning", "data analysis", "git", "react",
    "communication", "problem solving"
]

def detect_skills(text):
    content = text.lower()
    return [skill for skill in SKILLS if skill in content]
