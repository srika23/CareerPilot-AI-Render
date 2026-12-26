from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
import pymupdf

from .skills import detect_skills
from .views import MAX_PDF_BYTES


def resume_pdf(text):
    with pymupdf.open() as doc:
        doc.new_page().insert_text((72, 72), text)
        data = doc.tobytes()
    return SimpleUploadedFile("resume.pdf", data, content_type="application/pdf")


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
})
class InterviewFlowTests(TestCase):
    def test_questions_use_latest_resume(self):
        response = self.client.post("/analyze/", {"resume": resume_pdf("Python Django SQL")})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Practice questions based on this resume")
        response = self.client.get("/interview/")
        self.assertContains(response, "Python application")
        self.assertContains(response, "Django request")
        self.assertNotContains(response, "React in React")
        self.client.post("/analyze/", {"resume": resume_pdf("React JavaScript")})
        response = self.client.get("/interview/")
        self.assertContains(response, "promises and async/await")
        self.assertNotContains(response, "Python application")

    def test_no_resume_and_no_matching_skills(self):
        self.assertContains(self.client.get("/interview/"), "Upload a resume")
        self.client.post("/analyze/", {"resume": resume_pdf("Retail associate")})
        self.assertContains(self.client.get("/interview/"), "Upload a resume")

    def test_invalid_upload_clears_previous_analysis(self):
        self.client.post("/analyze/", {"resume": resume_pdf("Python")})
        bad = SimpleUploadedFile("broken.pdf", b"not a PDF")
        self.assertContains(self.client.post("/analyze/", {"resume": bad}), "could not read this PDF")
        self.assertContains(self.client.get("/interview/"), "Upload a resume")

    def test_oversized_upload(self):
        big = SimpleUploadedFile("large.pdf", b"x" * (MAX_PDF_BYTES + 1))
        self.assertContains(self.client.post("/analyze/", {"resume": big}), "smaller than 10 MB")

    def test_skill_boundaries(self):
        skills = detect_skills("JavaScript CSS MySQL C++")
        self.assertIn("javascript", skills)
        self.assertIn("c++", skills)
        self.assertNotIn("java", skills)
        self.assertNotIn("c", skills)
        self.assertNotIn("sql", skills)
