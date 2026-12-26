from django.shortcuts import render
import pymupdf

from .skills import detect_skills, interview_questions, suggest_roles

SESSION_SKILLS = "resume_skills"
MAX_PDF_BYTES = 10 * 1024 * 1024


def home(request):
    return render(request, "planner/home.html")


def analyze(request):
    context = {}
    if request.method == "POST":
        # Clear the previous analysis even if this upload fails validation.
        request.session.pop(SESSION_SKILLS, None)
        uploaded = request.FILES.get("resume")
        if not uploaded or not uploaded.name.lower().endswith(".pdf"):
            context["error"] = "Please upload a PDF resume."
        elif uploaded.size > MAX_PDF_BYTES:
            context["error"] = "Please upload a PDF smaller than 10 MB."
        else:
            try:
                with pymupdf.open(stream=uploaded.read(), filetype="pdf") as doc:
                    if doc.needs_pass:
                        context["error"] = "Please upload a PDF without a password."
                    else:
                        extracted = "\n".join(page.get_text() for page in doc)
                        skills = detect_skills(extracted)
                        # Keep only recognized skill names in the session, never the PDF or its text.
                        request.session[SESSION_SKILLS] = skills
                        context.update(
                            filename=uploaded.name,
                            skills=skills,
                            skill_count=len(skills),
                            roles=suggest_roles(skills),
                        )
            except (ValueError, RuntimeError):
                context["error"] = "We could not read this PDF. Please try another file."
    return render(request, "planner/results.html", context)


def interview(request):
    skills = request.session.get(SESSION_SKILLS, [])
    return render(request, "planner/interview.html", {
        "skills": skills,
        "questions": interview_questions(skills),
    })
