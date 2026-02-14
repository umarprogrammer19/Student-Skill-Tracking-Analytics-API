from fastapi import APIRouter, HTTPException, status
from src.schemas import (
    StudentResponse,
    StudentCreate,
    AssignSkillRequest,
    StudentSkillResponse,
)
from src.database import students, skills
from src.models import Student, StudentSkill
from typing import List

router = APIRouter()


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student_in: StudentCreate):
    for s in students:
        if s.email == student_in.email:
            raise HTTPException(status_code=400, detail="Email Already Registered")

    new_id = 1 if not students else students[-1].id + 1

    new_student = Student(
        id=new_id,
        name=student_in.name,
        email=student_in.email,
        age=student_in.age,
    )

    students.append(new_student)
    return new_student


@router.get("/", response_model=List[StudentResponse])
def get_students():
    return students


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):

    for s in students:
        if s.id == student_id:
            return s

    raise HTTPException(status_code=404, detail="Student not found")


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):

    for index, s in enumerate(students):
        if s.id == student_id:
            students.pop(index)
            return

    raise HTTPException(status_code=404, detail="Student not found")


@router.post("/{student_id}/skills", response_model=StudentSkillResponse)
def assign_skill(student_id: int, assignment: AssignSkillRequest):

    student = next((s for s in students if s.id == student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    skill = next((s for s in skills if s.id == assignment.skill_id), None)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")

    for existing in student.skills:
        if existing.skill_id == assignment.skill_id:
            raise HTTPException(
                status_code=400, detail="Student already has this skill"
            )

    student_skill = StudentSkill(
        student_id=student.id,
        skill_id=skill.id,
        proficiency_level=assignment.proficiency_level,
        assessment_score=assignment.assessment_score,
    )

    student.skills.append(student_skill)

    return StudentSkillResponse(
        student_id=student.id,
        skill_name=skill.name,
        proficiency_level=student_skill.proficiency_level,
        assessment_score=student_skill.assessment_score,
    )
