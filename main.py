from fastapi import FastAPI, HTTPException
from pydantic import BaseModel 

app = FastAPI() 
from fastapi.middleware.cors import CORSMiddleware
appp.add.middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=true ,
    allow_methods=["*"],
    allow_headers=["*"],    
)

class Student(BaseModel):
    id: int
    name: str 
    grade: float 

students = [
    Student(id=1, name="ahmed", grade=15.0),
    Student(id=2, name="amina", grade=16.0)
]

# 1. GET - Bsh tجib el-students lkol
@app.get("/students/")
def read_students():
    return students

# 2. POST - Bsh tزيد student jdid
@app.post("/student/")
def create_student(new_student: Student):
    students.append(new_student)
    return new_student

# 3. PUT - Bsh tbaddal (update) student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index] = updated_student
            return updated_student
    raise HTTPException(status_code=404, detail="Student not found")

# 4. DELETE - Bsh tfassa7 (delete) student (sal7na el-spaces hna!)
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student.id == student_id:
            students.pop(index)
            return {"message": "student deleted"}
    raise HTTPException(status_code=404, detail="Student not found")