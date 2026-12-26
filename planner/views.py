from django.shortcuts import render
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .skills import detect_skills
import pymupdf

def home(request):
    return render(request, "planner/home.html")

def analyze(request):
    context = {}
    if request.method == "POST" and request.FILES.get("resume"):
        uploaded = request.FILES["resume"]
        if uploaded.name.lower().endswith(".pdf"):
            data = uploaded.read()
            doc = pymupdf.open(stream=data, filetype="pdf")
            extracted = "\n".join(page.get_text() for page in doc)
            skills = detect_skills(extracted)
            context = {
                "filename": uploaded.name,
                "skills": skills,
                "skill_count": len(skills),
                "roles": ["Python Developer", "Web Developer", "Data Analyst"] if skills else ["Entry-Level Trainee"],
            }
        else:
            context["error"] = "Please upload a PDF resume."
    return render(request, "planner/results.html", context)

def interview(request):
    questions = [
        "Tell me about yourself.",
        "Explain one project you have completed.",
        "What are your strengths?",
        "How do you handle a difficult programming problem?",
        "Why are you interested in this role?",
    ]
    return render(request, "planner/interview.html", {"questions": questions})
