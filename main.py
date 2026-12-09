from fastapi import FastAPI 
from routers import student,teacher
from database import Base, engine

Base.metadata.create_all(bind=engine)

app= FastAPI(
    title ="Student-Portal",
    version = "1.0.1",
    description = "CRUD APPLICATION"
)
app.include_router(student.router)
app.include_router(teacher.router)