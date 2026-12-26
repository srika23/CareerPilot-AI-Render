import re

# Each topic includes a practical question for interview practice.
SKILL_QUESTIONS = {
    "python": "How would you handle exceptions in a Python application? Give an example.",
    "java": "How do interfaces and abstract classes differ in Java?",
    "c++": "How do you manage resource lifetimes in C++?",
    "c": "How do pointers and memory allocation work in C?",
    "django": "How would you structure a Django request from URL routing to the view and model?",
    "html": "How would you use semantic HTML to make a form accessible?",
    "css": "How would you make a layout responsive using CSS?",
    "javascript": "How do promises and async/await work in JavaScript?",
    "sql": "How would you use a SQL join to combine two related tables?",
    "mysql": "How would you investigate a slow query in MySQL?",
    "machine learning": "How would you evaluate a machine learning model on unseen data?",
    "data analysis": "How would you clean a messy dataset before analyzing it?",
    "git": "How would you resolve a merge conflict in Git?",
    "react": "How do state and props differ in React?",
    "communication": "Describe a time you explained a technical idea to a non-technical audience.",
    "problem solving": "Describe a difficult problem you solved and how you evaluated your solution.",
}

SKILLS = list(SKILL_QUESTIONS)

ROLE_SKILLS = {
    "Backend Developer": {"python", "java", "c++", "c", "django"},
    "Frontend Developer": {"html", "css", "javascript", "react"},
    "Data Analyst": {"sql", "mysql", "data analysis", "machine learning"},
    "Machine Learning Engineer": {"machine learning"},
}


def detect_skills(text):
    # Match complete terms so Java does not match JavaScript or C match CSS.
    return [
        skill for skill in SKILLS
        if re.search(r"(?<![\w+])" + re.escape(skill) + r"(?![\w+])", text, re.IGNORECASE)
    ]


def suggest_roles(skills):
    found = set(skills)
    return [role for role, relevant in ROLE_SKILLS.items() if found & relevant] or ["Entry-Level Trainee"]


def interview_questions(skills):
    supported = [skill for skill in skills if skill in SKILL_QUESTIONS]
    if not supported:
        return []
    questions = [
        f"Your resume mentions {skill}. Describe a project or task where you used it."
        for skill in supported[:2]
    ]
    questions.extend(SKILL_QUESTIONS[skill] for skill in supported[:3])
    return questions
