from sqlalchemy.orm import Session
from models import Student, Grade

def create_student(db: Session, name: str, age: int):
    student = Student(name=name, age=age)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def add_grade(db: Session, student_id: int, subject: str, score: float):
    grade = Grade(student_id=student_id, subject=subject, score=score)
    db.add(grade)
    db.commit()
    return grade
