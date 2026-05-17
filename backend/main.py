#day1

# from fastapi import FastAPI

# app = FastAPI()

# students = [
#     {"id": 1, "name": "Mounika", "marks": 95},
#     {"id": 2, "name": "Naresh", "marks": 88}
# ]

# @app.get("/")
# def home():
#     return {"message": "Backend Started 🚀"}

# @app.get("/students")
# def get_students():
#     return students

# @app.post("/students")
# def add_student(student: dict):
#     students.append(student)
#     return {"message": "Student added successfully"}

#day2
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Mounika", "marks": 95},
    {"id": 2, "name": "Naresh", "marks": 88},
    {"id": 3, "name": "Orange", "marks": 91}
]
@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"message": "Student not found"}
@app.get("/search")
def search_student(name: str):
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return {"message": "Student not found"}