from django.db import models

class ResumeAnalysis(models.Model):
    filename = models.CharField(max_length=255, blank=True)
    extracted_text = models.TextField(blank=True)
    detected_skills = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.filename or f"Resume analysis {self.pk}"
