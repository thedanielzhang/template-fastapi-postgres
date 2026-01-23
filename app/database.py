import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base


def get_database_url() -> str:
    """
    Get database URL with proper dialect for psycopg3.

    Converts legacy postgresql:// URLs to postgresql+psycopg://
    to ensure compatibility with psycopg3 driver.
    """
    url = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/template_db")
    # Convert postgres:// or postgresql:// to postgresql+psycopg:// for psycopg3
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


# Database connection URL - customize this in your .env file
# Format: postgresql+psycopg://username:password@host:port/database_name
DATABASE_URL = get_database_url()

# SQLAlchemy engine - add pool_size, max_overflow, etc. for production tuning
engine = create_engine(DATABASE_URL)

# Session factory - each request gets its own session via get_db()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for SQLAlchemy ORM models - inherit from this when creating models
Base = declarative_base()


def get_db():
    """Dependency that provides a database session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database with sample table and seed data.

    Customize this function to:
    - Add your own tables (or use Base.metadata.create_all(engine) with ORM models)
    - Modify seed data for your application
    - Add migrations using Alembic for production use
    """
    with engine.connect() as conn:
        # Sample table - replace with your own schema
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS sample_messages (
                id SERIAL PRIMARY KEY,
                content TEXT NOT NULL
            )
        """))

        # Seed data - runs only if table is empty
        result = conn.execute(text("SELECT COUNT(*) FROM sample_messages"))
        if result.scalar() == 0:
            conn.execute(text("INSERT INTO sample_messages (content) VALUES ('Hello World')"))

        conn.commit()
