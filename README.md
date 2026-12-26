# CareerPilot AI

Django application for PDF resume skill analysis and interview practice.

Upload a text-based PDF, select **Analyze Resume**, then open **Practice questions based on this resume**. Questions use the skills detected in the latest upload in your browser session. The app supports PDFs up to 10 MB and uses predefined questions. It does not call an external AI service.

- [Live demo](https://careerpilot-ai-render.onrender.com/)
- [Source repository](https://github.com/srika23/CareerPilot-AI-Render)
- [Architecture](Architecture.md)

## Local development

Create and activate a Python virtual environment, then run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Run the automated tests with `python manage.py test planner`.

## Render deployment

Create a Python Web Service with the repository root as the root directory.

Build command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

Start command

```bash
python manage.py migrate && gunicorn careerpilot.wsgi:application --bind 0.0.0.0:$PORT
```

Set `DJANGO_SECRET_KEY` to a randomly generated secret, `DEBUG` to `False`, and `ALLOWED_HOSTS` to the service hostname without the scheme. Set `DATABASE_URL` to a PostgreSQL connection URL for persistent storage. Without it the app uses SQLite, which is ephemeral on Render's default filesystem.

The app uses WhiteNoise for static assets.
