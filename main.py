from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import random

app = FastAPI()


class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=15, le=60)
    phone: str = Field(..., min_length=10, max_length=11)
    course: str
    note: Optional[str] = Field(default=None, max_length=200)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value):
        if value.strip() == "":
            raise ValueError("Họ tên không được để trống")
        return value.strip().title()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not value.isdigit():
            raise ValueError("Số điện thoại chỉ được chứa chữ số")
        return value


@app.post("/students/register")
def register_student(student: StudentRegister):

    register_code = "STU" + str(random.randint(1000, 9999))

    return {
        "message": "Đăng ký học viên thành công",
        "register_code": register_code,
        "data": {
            "full_name": student.full_name,
            "email": student.email,
            "age": student.age,
            "phone": student.phone,
            "course": student.course.lower(),
            "note": student.note.lower() if student.note else None
        }
    }