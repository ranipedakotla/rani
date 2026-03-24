from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str
class userResponse(UserCreate):
    id: int
    class Config:
        from_attributes = True

class StudentCreate(BaseModel):
    name: str
    department: str
    phone: str
    email: EmailStr

class StudentResponse(StudentCreate):
    id: int
    class Config:
        from_attributes = True

class TeacherCreate(BaseModel):
    name: str
    subject: str
    phone: str
    email: EmailStr
    qualification: Optional[str]
    years_of_experience: Optional[int]

class TeacherResponse(TeacherCreate):
    id: int
    class Config:
        from_attributes = True

class StaffCreate(BaseModel):
    name: str
    position: str
    phone: str
    email: EmailStr

class StaffResponse(StaffCreate):
    id: int
    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# -------- REFRESH --------
class RefreshRequest(BaseModel):
    refresh_token: str