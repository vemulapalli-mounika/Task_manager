from fastapi import FastAPI

app = FastAPI()

# Fake database
students = []

# GET - get all students
@app.get("/students")
def get_students():
    return students

# POST - add a student
@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return {"message": "Student added successfully"}