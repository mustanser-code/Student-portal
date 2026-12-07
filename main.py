from fastapi import FastAPI , HTTPException , Depends 
from database import engine,Sessionlocal,Base , get_db
from model import Student , Teacher
from schema import StudentCreate
from sqlalchemy.orm import Session
from routers import student , teacher
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title ="Student-Portal",
    version = "1.0.1",
    description = "CRUD APPLICATION"
)
app.include_router(student.router)
app.include_router(teacher.router)