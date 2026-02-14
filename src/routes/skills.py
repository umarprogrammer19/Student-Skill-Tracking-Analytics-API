from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from src.models import Skill, SkillCategory
from src.schemas import SkillCreate, SkillResponse
from src.database import skills

router = APIRouter()


@router.post("/", response_model=SkillResponse, status_code=status.HTTP_201_CREATED)
def create_skill(skill_in: SkillCreate):
    for s in skills:
        if s.name.lower() == skill_in.name.lower():
            raise HTTPException(status_code=400, detail="Skill already exists")

    new_id = 1 if not skills else skills[-1].id + 1
    new_skill = Skill(id=new_id, name=skill_in.name, category=skill_in.category)

    skills.append(new_skill)
    return new_skill


@router.get("/", response_model=List[SkillResponse])
def get_skills(category: Optional[SkillCategory] = Query(None)):
    if category:
        return [s for s in skills if s.category == category]
    return skills
