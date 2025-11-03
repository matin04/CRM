from pydantic import BaseModel
from enum import Enum
from typing import Optional, List

class RoleEnum(str, Enum):
    admin = "admin"
    teacher = "teacher"
    student = "student"

class UserBase(BaseModel):
    username: str
    role: RoleEnum

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    username: str
    role: RoleEnum
    class Config:
        from_attributes = True

class CourseBase(BaseModel):
    title: str

class CourseCreate(CourseBase):
    pass

class CourseResponse(CourseBase):
    id: int
    class Config:
        from_attributes = True

class GradeBase(BaseModel):
    value: int

class GradeCreate(GradeBase):
    student_id: int
    course_id: int

class GradeResponse(GradeBase):
    id: int
    student_id: int
    course_id: int
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None

