# Local setup

## Requirements
- Python 3.10 or newer
- Internet access for the initial package install

## Windows PowerShell
1. Clone: `git clone https://github.com/ceezer2006/AI-Literacy-Hub.git`
2. Enter: `cd AI-Literacy-Hub`
3. Create a virtual environment: `py -m venv .venv`
4. Activate it: `.venv\\Scripts\\Activate.ps1`
5. Install: `python -m pip install -r requirements.txt`
6. Create tables: `python manage.py migrate`
7. Load curriculum: `python manage.py seed_courses`
8. Create admin: `python manage.py createsuperuser`
9. Run: `python manage.py runserver`
10. Open http://127.0.0.1:8000/

Register a learner account from the home page. Visit `/admin/` with the superuser account to edit courses, lessons and questions.

SQLite is used locally. Before public deployment, set a secure `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0` and suitable `DJANGO_ALLOWED_HOSTS`. Do not use Django's development server in production.
