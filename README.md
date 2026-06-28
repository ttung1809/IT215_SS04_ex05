Đây là một lời giải đáp ứng đầy đủ yêu cầu và có thêm phần **sáng tạo** (tự sinh mã đăng ký và chuẩn hóa dữ liệu).

## `main.py`

```python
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
```

---

# Cách chạy

```bash
uvicorn main:app --reload
```

Mở:

```
http://127.0.0.1:8000/docs
```

---

# Test thành công

Request:

```json
{
  "full_name": "Nguyen Van A",
  "email": "vana@example.com",
  "age": 20,
  "phone": "0987654321",
  "course": "Python",
  "note": "Muon hoc lop buoi toi"
}
```

Response:

```json
{
  "message": "Đăng ký học viên thành công",
  "register_code": "STU4821",
  "data": {
    "full_name": "Nguyen Van A",
    "email": "vana@example.com",
    "age": 20,
    "phone": "0987654321",
    "course": "python",
    "note": "muon hoc lop buoi toi"
  }
}
```

---

# Các trường hợp FastAPI tự báo lỗi

### Thiếu email

```json
{
  "detail": [...]
}
```

---

### Tuổi nhỏ hơn 15

```json
{
  "age": 10
}
```

→ Báo lỗi validate.

---

### Tuổi lớn hơn 60

```json
{
  "age": 70
}
```

→ Báo lỗi validate.

---

### Phone chứa chữ

```json
{
  "phone": "09876abcde"
}
```

→ Báo lỗi:

```
Số điện thoại chỉ được chứa chữ số
```

---

### Phone ngắn hơn 10 số

```json
{
  "phone": "012345"
}
```

→ Báo lỗi validate.

---

### Note dài hơn 200 ký tự

→ Báo lỗi validate.

---
