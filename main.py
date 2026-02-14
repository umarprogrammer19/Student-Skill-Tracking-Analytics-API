from fastapi import FastAPI
from src.routes import students, skills

app = FastAPI(
    title="Student Skill Tracking API",
    description="A class project for tracking student skills and analytics.",
    version="1.0.0",
)

app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(skills.router, prefix="/skills", tags=["Skills"])


@app.get("/")
def root():
    return {"message": "Welcome to the Student Analytics API"}
