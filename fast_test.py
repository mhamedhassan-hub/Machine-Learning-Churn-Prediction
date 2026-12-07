from fastapi import FastAPI
from pydantic import BaseModel

 
class output(BaseModel):
    message: str    

class student(BaseModel):
    name: str
    age: int
    grade: str

students = {
    1: student(name="Alice", age=20, grade="A"),
    2: student(name="Bob", age=22, grade="B")
}
app = FastAPI()

@app.get("/")
async def hey():
    return {"message": "Hello World"}

@app.get("/students")
async def get_students():
    return list(students.values())

@app.post("/add_student")
async def add_student(new_student: student):
    students[len(students) + 1] = new_student
    # In a real application, you would add the student to your database here
    return output(message=f"Student added successfully: {new_student.name}, Age: {new_student.age}, Grade: {new_student.grade}")