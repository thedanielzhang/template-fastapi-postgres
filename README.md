# Backend Template

A minimal FastAPI backend template with PostgreSQL and CORS support.

## Stack

- **FastAPI** - Modern async Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Relational database
- **Uvicorn** - ASGI server
- **python-dotenv** - Environment variable management

## Setup

### 1. PostgreSQL

Install and start PostgreSQL, then create the database:

```bash
# macOS (Homebrew)
brew install postgresql@17
brew services start postgresql@17

# Create database
createdb template_db
```

### 2. Python Environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configuration

Copy `.env.example` to `.env` and update values:

```bash
cp .env.example .env
```

- `DATABASE_URL` - PostgreSQL connection string (defaults to postgresql://postgres:postgres@localhost:5432/template_db)
- `FRONTEND_ORIGIN` - Allowed CORS origin (defaults to http://localhost:1234)

## Development

```bash
uvicorn app.main:app --reload
```

Runs the API server at http://localhost:8000 with auto-reload. On first run, the `sample_messages` table is created and seeded with "Hello World".

## API Documentation

FastAPI auto-generates interactive docs:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
