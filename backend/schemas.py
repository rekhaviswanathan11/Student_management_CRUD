"""
schemas.py
----------
While models.py defines the SQL TABLE shape, schemas.py defines the
JSON shape that goes in HTTP request bodies and response bodies.

Why two separate things?
- models.py  -> talks to the DATABASE (rows, columns)
- schemas.py -> talks to the NETWORK (JSON sent/received over HTTP)

FastAPI uses these Pydantic schemas to:
1. Validate incoming JSON (e.g. reject request if "age" is not a number)
2. Auto-generate API documentation (visit /docs to see it)
3. Shape the JSON that gets sent back in the response
"""

from pydantic import BaseModel, EmailStr


class StudentBase(BaseModel):
    name: str
    email: EmailStr
    age: int
    course: str


# Used when CREATING a student -> this is the expected request BODY for POST
class StudentCreate(StudentBase):
    pass


# Used when UPDATING a student -> expected request BODY for PUT
class StudentUpdate(StudentBase):
    pass


# Used when RETURNING a student -> shape of the response BODY
class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True  # allows converting SQLAlchemy objects -> JSON
