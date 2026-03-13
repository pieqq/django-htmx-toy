# Toy Django HTMX

A small Django project for managing items and playing with HTMX.

## What it does

- Create items with a simple form.
- View items in a table with:
  - Date Created
  - Item Name
- Paginate the list (10 items per page) using HTMX.
- Select items across different pages and delete them in one action.

## Tech stack

- Python 3
- Django
- HTMX (loaded from CDN in the list template)
- SQLite (default Django database)

## Project structure

- `config/` - Django project settings and root URLs
- `items/` - App containing model, views, URLs, forms, and templates
- `manage.py` - Django management entrypoint

## Setup

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install django
python manage.py migrate
```

## Run

```bash
. .venv/bin/activate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Main pages

- `/` - Item listing page (HTMX pagination + bulk delete)
- `/add/` - Add item form
