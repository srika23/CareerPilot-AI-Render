# CareerPilot AI Architecture

## Overview

CareerPilot AI is a Django web application for PDF resume skill analysis and interview practice. Django renders HTML templates on the server. WhiteNoise serves collected static assets.

## Components

| Component | Responsibility |
| --- | --- |
| `careerpilot/settings.py` | Django configuration, environment variables, database and static file settings |
| `careerpilot/urls.py` | Routes home, resume analysis, interview practice and admin requests |
| `careerpilot/wsgi.py` | WSGI entry point used by Gunicorn |
| `planner/views.py` | Handles page requests, extracts PDF text and prepares results and session-based interview questions |
| `planner/skills.py` | Matches extracted text against predefined skills and selects related questions and roles |
| `planner/templates/planner/` | Server-rendered pages and shared layout |
| `planner/static/css/style.css` | Application styling |
| `planner/models.py` | Defines the ResumeAnalysis model; the current analysis view does not save records |
| `planner/migrations/` | Database schema migrations |

## Request flow

```mermaid
flowchart TD
    Browser[Web browser] --> Gunicorn[Gunicorn WSGI server]
    Gunicorn --> Django[Django URL routing]
    Django --> Home[Home view]
    Django --> Analyze[Analyze view]
    Django --> Interview[Interview view]
    Analyze --> PDF[PyMuPDF text extraction]
    PDF --> Skills[Skill keyword matching]
    Skills --> Session[Session skill names]
    Session --> Interview
    Skills --> Results[Results template]
    Home --> Templates[HTML templates]
    Interview --> Templates
    Results --> Browser
    Templates --> Browser
    Gunicorn --> WhiteNoise[WhiteNoise static files]
    WhiteNoise --> Browser
```

1. The user submits a PDF through the home page form.
2. The analysis view extracts text with PyMuPDF and matches keywords using `detect_skills`.
3. The results page shows detected skills and predefined role suggestions. Interview practice uses the latest detected skills in the browser session to select relevant questions.

The current implementation uses keyword matching and predefined question templates. It does not call an external AI model or save uploaded resumes or extracted text. Only recognized skill names are stored in the Django session. If no supported skills are found, the interview page prompts for another resume.

## Deployment

Render runs the Python web service from the GitHub repository. The build installs dependencies and collects static files. The start command applies migrations and launches Gunicorn on Render's `PORT`.

Configuration uses `DJANGO_SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS`. An optional `DATABASE_URL` enables PostgreSQL. Without it, Django uses SQLite, which is ephemeral on Render's default filesystem.

## Operational considerations

Keep the Django secret out of source control. For a production service, configure persistent PostgreSQL if database records need to survive redeployments. Before handling untrusted uploads at scale, add PDF size limits, malformed-file handling and appropriate request throttling.
