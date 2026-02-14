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


class SkillBase(BaseModel):
    name: str
    category: SkillCategory


class SkillCreate(SkillBase):
    pass


class SkillResponse(SkillBase):
    id: int

    class Config:
        from_attributes = True


class AssignSkillRequest(BaseModel):
    skill_id: int
    proficiency_level: int = Field(..., ge=1, le=5, description="Level 1-5")
    assessment_score: int = Field(..., ge=0, le=100, description="Score 0-100")


class StudentSkillResponse(BaseModel):
    student_id: int
    skill_name: str
    proficiency_level: int
    assessment_score: int
