"""
main.py
-------
This is the entry point of our backend. It defines the API "routes"
(URLs) that the React frontend will send HTTP requests to.

Each route below is a mapping of:
    HTTP METHOD + URL  -->  Python function  -->  SQL operation  -->  HTTP response

Run this file with:
    uvicorn main:app --reload

Then visit http://localhost:8000/docs to see auto-generated,
interactive API documentation (FastAPI builds this for free from
our schemas.py types).
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db

# This line tells SQLAlchemy: "look at all my models and create the
# matching SQL tables if they don't already exist."
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")

# --- CORS (Cross-Origin Resource Sharing) ---
# The React app runs on a different "origin" (e.g. http://localhost:3000)
# than the API (http://localhost:8000). Browsers block requests between
# different origins by default for security. This middleware tells the
# browser: "it's OK, requests from these origins are allowed."
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------
# CREATE  ->  HTTP POST /students
# ---------------------------------------------------------------
@app.post("/students", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    """
    Request:  POST /students   body: {"name": "...", "email": "...", "age": 20, "course": "..."}
    Response: 201 Created      body: the newly created student (with its generated id)
    """
    # Check email isn't already used
    existing = db.query(models.Student).filter(models.Student.email == student.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="A student with this email already exists")

    new_student = models.Student(**student.dict())  # Python object, not yet in DB
    db.add(new_student)      # stage an INSERT
    db.commit()               # actually run: INSERT INTO students (...) VALUES (...)
    db.refresh(new_student)   # reload the object so it includes the auto-generated id
    return new_student


# ---------------------------------------------------------------
# READ (all)  ->  HTTP GET /students
# ---------------------------------------------------------------
@app.get("/students", response_model=List[schemas.StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    """
    Request:  GET /students
    Response: 200 OK   body: [ {student1}, {student2}, ... ]
    Runs SQL equivalent to: SELECT * FROM students;
    """
    return db.query(models.Student).all()


# ---------------------------------------------------------------
# READ (one)  ->  HTTP GET /students/{id}
# ---------------------------------------------------------------
@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    """
    Request:  GET /students/5
    Response: 200 OK with student, or 404 if not found
    Runs SQL equivalent to: SELECT * FROM students WHERE id = 5;
    """
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


# ---------------------------------------------------------------
# UPDATE  ->  HTTP PUT /students/{id}
# ---------------------------------------------------------------
@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, updated: schemas.StudentUpdate, db: Session = Depends(get_db)):
    """
    Request:  PUT /students/5   body: {"name": "...", "email": "...", "age": 21, "course": "..."}
    Response: 200 OK with the updated student, or 404 if not found
    Runs SQL equivalent to: UPDATE students SET ... WHERE id = 5;
    """
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for field, value in updated.dict().items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return student


# ---------------------------------------------------------------
# DELETE  ->  HTTP DELETE /students/{id}
# ---------------------------------------------------------------
@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    """
    Request:  DELETE /students/5
    Response: 204 No Content (success, nothing to return), or 404 if not found
    Runs SQL equivalent to: DELETE FROM students WHERE id = 5;
    """
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
    return None
