from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from src.models import SkillCategory


class StudentBase(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(..., gt=15, description="Age must be greater than 15")

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    
    class Config:
        from_attributes = True

