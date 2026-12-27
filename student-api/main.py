from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Student API")

students = {}
next_id = 1


class Student(BaseModel):
    name: str = Field(min_length=1)
    email: str
    age: int = Field(ge=18, le=70)


class StudentUpdate(BaseModel):
    name: str = Field(min_length=1)


# Ogrenci olusturma
@app.post("/students", status_code=201)
def create_student(student: Student):
    global next_id

    for item in students.values():
        if item["email"] == student.email:
            raise HTTPException(409, "Email already exists")

    data = {"id": next_id, **student.model_dump()}
    students[next_id] = data
    next_id += 1

    return data


# Ogrenci getirme
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(404, "Student not found")

    return students[student_id]


# Ogrenci guncelleme
@app.patch("/students/{student_id}")
def update_student(student_id: int, student: StudentUpdate):
    if student_id not in students:
        raise HTTPException(404, "Student not found")

    students[student_id]["name"] = student.name
    return students[student_id]


# Ogrenci silme
@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(404, "Student not found")

    del students[student_id]
    return Response(status_code=204)