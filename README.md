# FastAPI_Learning

Small example FastAPI project used for learning and experimentation.

## Repo notes

- Added a `.gitignore` to exclude virtual environments, caches, database files, and editor settings.

## Quick start

1. Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

1. Install dependencies (project uses `pyproject.toml`):

```bash
pip install -U pip
pip install -r requirements.txt  # if you prefer requirements, or use poetry/poetry.lock
```

1. Run the app (adjust command to your runner):

```bash
uvicorn main:app --reload
```

## Git

Initialize a git repo (if not already) and make the first commit:

```bash
git init
git add .
git commit -m "Initial commit"
```

The `.gitignore` file will prevent committing virtual environments, caches, and local database files.
