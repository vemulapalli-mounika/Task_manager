from fastapi import FastAPI
app=FastAPI()
students=[
    {"id":1,"name":"mounika","marks":80},
    {"id":2,"name":"orange","marks":95}
]
@app.get("/")
def home():
    return {"message":"welcome to the Home of this project"}

@app.get("/students")
def students_get():
    return students

@app.get("/students/{id}")
def student_para(id:int):
    for student in students:
        if(student["id"]==id):
            return student
    return {"message":"no data found"}

@app.get("/search")
def student_que(name:str):
    for student in students:
        if(student["name"]==name):
            return student
    return {"message":"no data found"}

from pydantic import BaseModel
class Student(BaseModel):
    id:int
    name:str
    marks:int
@app.post("/students")
def add_student(student:Student):
    students.append(student.dict())
    return{ "message":"Added studnet successfylly by pydantics"}

@app.put("/students/{id}")
def put_data(id:int):
    for student in students:
        if (student["id"]==id):
            student["name"]="apple"
            return {"message":"modify the name"}
    return {"message":"no data found"}
@app.delete("/students/{id}")
def delete_data(id:int):
    for student in students:
        if(student["id"]==id):
            students.remove(student)
            return {"message":"deleted successfully"}
    return {"message":"no data found"}



        
