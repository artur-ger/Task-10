from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database_operations import StudentDB

app = FastAPI()
db = StudentDB()

# Pydantic-модель для создания и обновления студента
class StudentCreate(BaseModel):
    last_name: str
    first_name: str
    faculty: str
    subject: str
    score: float

class StudentUpdate(BaseModel):
    last_name: str = None
    first_name: str = None
    faculty: str = None
    subject: str = None
    score: float = None

# CRUD-эндпоинты

@app.post("/students/")
def create_student(student: StudentCreate):
    new_student = db.create_student(
        last_name=student.last_name,
        first_name=student.first_name,
        faculty=student.faculty,
        subject=student.subject,
        score=student.score
    )
    return new_student

@app.get("/students/{student_id}")
def read_student(student_id: int):
    student = db.get_student_by_id(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.get("/students/")
def read_all_students():
    return db.get_all_students()

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentUpdate):
    updated = db.update_student(
        student_id,
        last_name=student.last_name,
        first_name=student.first_name,
        faculty=student.faculty,
        subject=student.subject,
        score=student.score
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    deleted = db.delete_student(student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}