from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
import schemas, crud, models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student API v2")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students", response_model=schemas.StudentOut)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student.name, student.age)

@app.post("/grades")
def add_grade(grade: schemas.GradeCreate, db: Session = Depends(get_db)):
    crud.add_grade(db, grade.student_id, grade.subject, grade.score)
    return {"message": "Grade added"}

@app.get("/students", response_model=list[schemas.StudentOut])
def get_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()