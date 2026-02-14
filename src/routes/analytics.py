from fastapi import APIRouter
from src.database import students, skills

router = APIRouter()


@router.get("/students/{student_id}/average-proficiency")
def get_student_average_proficiency(student_id: int):
    student = next((s for s in students if s.id == student_id), None)
    if not student:
        return {"error": "Student not found"}

    if not student.skills:
        return {"student_id": student_id, "average_proficiency": 0}

    total_proficiency = sum(s.proficiency_level for s in student.skills)
    avg = total_proficiency / len(student.skills)

    return {"student_id": student_id, "average_proficiency": round(avg, 2)}


@router.get("/top-students")
def get_top_students():
    student_scores = []
    for s in students:
        if not s.skills:
            continue

        avg_score = sum(k.assessment_score for k in s.skills) / len(s.skills)
        student_scores.append({"id": s.id, "name": s.name, "average_score": avg_score})

    top_3 = sorted(student_scores, key=lambda x: x["average_score"], reverse=True)[:3]
    return top_3


@router.get("/most-popular-skill")
def get_most_popular_skill():
    if not students:
        return {"message": "No data available"}

    skill_counts = {}

    for s in students:
        for sk in s.skills:
            skill_id = sk.skill_id
            skill_counts[skill_id] = skill_counts.get(skill_id, 0) + 1

    if not skill_counts:
        return {"message": "No skills assigned yet"}

    popular_skill_id = max(skill_counts, key=skill_counts.get)
    count = skill_counts[popular_skill_id]

    skill_obj = next((k for k in skills if k.id == popular_skill_id), None)

    return {
        "most_popular_skill": skill_obj.name if skill_obj else "Unknown",
        "student_count": count,
    }


@router.get("/job-ready")
def get_job_ready_students():
    """
    Job Ready Definition:
    1. At least 3 skills
    2. Average assessment score > 75
    """
    ready_students = []

    for s in students:
        skill_count = len(s.skills)
        if skill_count < 3:
            continue

        avg_score = sum(k.assessment_score for k in s.skills) / skill_count

        if avg_score > 75:
            ready_students.append(
                {
                    "id": s.id,
                    "name": s.name,
                    "skill_count": skill_count,
                    "average_score": round(avg_score, 2),
                }
            )

    return {"job_ready_students": ready_students}
