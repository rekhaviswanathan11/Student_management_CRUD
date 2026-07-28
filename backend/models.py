"""
models.py
---------
This defines the shape of our SQL table using a Python class.
SQLAlchemy reads this class and creates a matching SQL table:

    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name VARCHAR,
        email VARCHAR UNIQUE,
        age INTEGER,
        course VARCHAR
    );

Every row in that table becomes a Python "Student" object we can
work with normally (student.name, student.age, etc.).
"""

from sqlalchemy import Column, Integer, String
from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String, nullable=False)
