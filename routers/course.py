from fastapi import APIRouter , Depends , HTTPException , status 
from database import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from model import Course
from schema import CourseCreate

router = APIRouter()

@router.post('/course')
def courseregistration (course :CourseCreate,
                        db:Session = Depends(get_db)):

    data = Course(**course.model_dump())

    db.add(data)
    db.commit()
    db.rollback()
    db.refresh(data)
    return data

@router.get('/course/{course_id}')
def coursegetbyid (course_id : str ,
                   db:Session = Depends(get_db)):
    statment = select(Course).where(Course.course_code == course_id )
    data = db.execute(statment).scalars().first()
    if data is None:
        raise HTTPException(status_code = 404,
                            detail = "NOT FOUND")
    return data

@router.get("/course")
def allcourse(db:Session = Depends(get_db)):


    statment = select(Course)
    data = db.execute(statment).scalars().all()

    return data
