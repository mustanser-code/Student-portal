from fastapi import FastAPI , HTTPException , Depends 
from database import engine,Sessionlocal,Base , get_db
from model import Student
from schema import StudentCreate
from sqlalchemy.orm import Session
from Router import student_endpoints
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title ="Student-Portal",
    version = "1.0.1",
    description = "CRUD APPLICATION"
)
app.include_router(student_endpoints.router)