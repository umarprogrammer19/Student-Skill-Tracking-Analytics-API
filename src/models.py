from enum import Enum


class SkillCategory(str, Enum):
    FRONTEND = "Frontend"
    BACKEND = "Backend"
    DEVOPS = "DevOps"
    AI = "AI"


class Student:
    def __init__(self, id: int, name: str, email: str, age: int):
        self.id = id
        self.name = name
        self.email = email
        self.age = age
        self.skills = []


class Skill:
    def __init__(self, id: int, name: str, category: SkillCategory):
        self.id = id
        self.name = name
        self.category = category


class StudentSkill:
    def __init__(
        self,
        student_id: int,
        skill_id: int,
        proficiency_level: int,
        assessment_score: int,
    ):
        self.student_id = student_id
        self.skill_id = skill_id
        self.proficiency_level = proficiency_level
        self.assessment_score = assessment_score
