# SkillSwap Sprint 1

Sprint 1 foundation for the SkillSwap peer-to-peer skill exchange platform.

## Included

- Custom user model with registration, login/logout, profile editing, and OTP-based password reset
- Skill listing create, read, update, and delete flows
- Search and category filtering for listings
- MySQL-ready configuration with SQLite fallback for local development

## Run locally

1. Create and activate the virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and adjust values if using MySQL.
4. Run `python manage.py migrate`.
5. Run `python manage.py createsuperuser`.
6. Run `python manage.py runserver`.
