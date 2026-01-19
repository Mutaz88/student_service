from pydantic import BaseModel
from typing import List

class GradeCreate(BaseModel):
    subject: str
    score: float
    student_id: int

class GradeOut(BaseModel):
    subject: str
    score: float
    class Config:
        orm_mode = True

class StudentCreate(BaseModel):
    name: str
    age: int

class StudentOut(BaseModel):
    id: int
    name: str
    age: int
    grades: List[GradeOut]
    class Config:
        orm_mode = True
