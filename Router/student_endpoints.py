from fastapi import APIRouter ,HTTPException , Depends , status 
from database import engine , Sessionlocal , get_db 
from sqlalchemy.orm import Session  
from sqlalchemy import select
from model import Student
from schema import StudentCreate

router = APIRouter()

@router.post("/student",status_code = status.HTTP_201_CREATED)
def addstudent(Std : StudentCreate , db:Session = Depends (get_db)):

    newstudent = model.Student(**Std.model_dump())

    db.add(newstudent)
    db.commit()
    db.refresh(newstudent)
    return newstudent

@router.get("/student",status_code = status.HTTP_201_CREATED)
def all_std(db:Session = Depends(get_db)):
    statement = select (Student)
    data = db.scalars(statement).all()
    return data
