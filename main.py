from fastapi import FastAPI, HTTPException
from courses_service import courses
from pydantic import BaseModel, Field
import student_repo

app=FastAPI()
base_path="/api"
class Student(BaseModel):
    
    name:str = Field(..., min_Length=3, max_length=15)
    course:str = Field(..., min_Length=3, max_Length=15)
    fee:int | int =Field(..., gt=0)


@app.get(f"{base_path}/students")
def get_all_students():
    return student_repo.get_students()
@app.post(f"{base_path}/students",status_code=201)
def create_student(student:Student):
    return student_repo.insert_student(student)# @app.get("/welcome")
@app.put(f"{base_path}/students/{{student_id}}/update",status_code=200)
def update_students(student_id: int, student: Student):
    return student_repo.update_student(student_id, student)
@app.get(f"{base_path}/students/{{student_id}}",status_code=200)
def get_student(student_id: int):
    return student_repo.get_student_by_id(student_id)
@app.delete(f"{base_path}/students/{{student_id}}/delete",status_code=200)
def delete_students(student_id:int):
    return student_repo.delete_student(student_id)
# def welcome_msg():
#     return {
#         "message":"Welcome to FastAPI"
#     }
# @app.get("/greet")
# def greet():
#     return {
#         "message":"Welcome to ashok it "
#     }
# @app.get("/courses")
# def get_courses():
#     return courses

# @app.get("/courses/{course_id}")
# def courses_by_id(course_id:int):
#     course=courses.get(course_id)
#     if course is None:
#         raise HTTPException(
#             status_code=400,
#             detail="Course not found "
#         )
#     return course
