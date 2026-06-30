# Input API nhận là gì?
# API nhận dữ liệu từ Request Body gồm 2 thông tin:
# {
#     "student_id": 1,
#     "course_id": 2
# }
# student_id: Mã học viên cần đăng ký.
# course_id: Mã khóa học mà học viên muốn đăng ký.

# Output khi thành công trả về giá trị gì?
# Nếu đăng ký thành công, API:
# Trả về HTTP Status Code 201 Created.
# Trả về thông tin đăng ký vừa được tạo.

# Output khi thất bại trả về giá trị gì?
# API trả về HTTP Status Code 4xx cùng thông báo lỗi tương ứng.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class CreateRegistrations(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code = 201)
def create_registrations(registration: CreateRegistrations):
    student_found = False
    for student in students:
        if student["id"] == registration.student_id:
            student_found = True
            break

    if not student_found:
        raise HTTPException(status_code = 404, detail= "Student not found")

    course = None
    for c in courses:
        if c["id"] == registration.course_id:
            course = c
            break

    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    for r in registrations:
        if (r["student_id"] == registration.student_id and r["course_id"] == registration.course_id):
            raise HTTPException(status_code = 400, detail = "Student already registered this course")

    count = 0
    for r in registrations:
        if r["course_id"] == registration.course_id:
            count += 1

    if count >= course["capacity"]:
        raise HTTPException(
            status_code = 400,
            detail = "Course is full"
        )

    add_new_registration = {
        "id": max(r["id"] for r in registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }
    registrations.append(add_new_registration)
    return add_new_registration