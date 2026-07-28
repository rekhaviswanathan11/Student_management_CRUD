"""
database.py
------------
This file sets up the connection between our Python backend and the SQL database.

We use SQLAlchemy, which is an ORM (Object Relational Mapper).
An ORM lets us write Python classes instead of raw SQL strings,
and it translates our Python code into SQL commands behind the scenes.

We're using SQLite here because it needs ZERO setup (no server to install) -
it's just a single file "students.db" on disk. This is genuine SQL underneath.

If you later want a "real" production database (PostgreSQL / MySQL),
you only need to change ONE line: SQLALCHEMY_DATABASE_URL below.
Everything else (models.py, main.py) stays exactly the same - that's
the whole point of using an ORM.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# --- 1. Where is our database? ---
# SQLite: stores everything in a local file called students.db
SQLALCHEMY_DATABASE_URL = "sqlite:///./students.db"

# If you wanted PostgreSQL instead, it would look like:
# SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/student_db"

# --- 2. The "engine" is the actual connection to the database ---
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # only needed for SQLite
)

# --- 3. A "Session" is a temporary conversation with the database ---
# We open a session, do some work (add/read/update/delete), then close it.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# --- 4. Base class that our models (tables) will inherit from ---
Base = declarative_base()


def get_db():
    """
    This is a 'dependency' that FastAPI will call for every request.
    It opens a database session, hands it to the endpoint function,
    and makes sure it's closed afterward (even if an error happens).
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
