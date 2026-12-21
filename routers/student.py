from fastapi import APIRouter, HTTPException , Depends , status 
from sqlalchemy.orm import Session 
from sqlalchemy import select
from model import Student
from schema.student import StudentCreate , responseCreate
from database import get_db

router = APIRouter(prefix = '/student',
                   tags = ['Student'])
@router.post('/',
             response_model = responseCreate,
             status_code = status.HTTP_201_CREATED)

def createstudent(student: StudentCreate,
                  db : Session = Depends(get_db)):

    new_student = Student(**student.model_dump())

    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student
@router.get('/',
            response_model = responseCreate,
            status_code = status.HTTP_200_OK)
def getstudent(db:Session = Depends(get_db)):

    #using sqlalchemy get into database table first
    query = select(Student)
    data = db.scalars(query).all()
    return data
