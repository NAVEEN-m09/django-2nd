# Django 2nd

A Django project located in `unit/` with apps including `travellop`, `base`, and `base_app`.

## Requirements

- Python 3.11+
- pip

## Quick Start

```bash
cd unit
python -m venv .venv
.venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Project Structure

- `unit/manage.py` - Django entry point
- `unit/unit/settings.py` - project settings
- `unit/travellop/` - app with templates (including appointment page)
- `unit/base/`, `unit/base_app/` - additional apps

## Notes

- Default DB is SQLite (`unit/db.sqlite3`).
- `venv/` exists at repo root as a local environment and is not source code.
