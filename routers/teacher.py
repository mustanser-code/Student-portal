from fastapi import APIRouter ,Depends 
from database import  get_db
from sqlalchemy.orm import Session 
from model import Teacher
from schema import TeacherCreate 
from sqlalchemy import select

router = APIRouter()

@router.post('/teacher',status_code = 201)
def newteacher(tec : TeacherCreate , 
               db  : Session = Depends(get_db)):

    newteacher = Teacher(**tec.model_dump())

    db.add(newteacher)
    db.commit()
    db.refresh(newteacher)
    return newteacher

@router.post('/teacher/bulk',status_code = 201)
def bulkinsertion(teacher: list[TeacherCreate],
                  db:Session = Depends(get_db)):

    bulk_teacher = [
        Teacher(**tec.model_dump())
        for tec in teacher
    ]

    try:
        db.add_all(bulk_teacher)
        db.commit()
        for tec in teacher:
            db.refresh(tec)
        return bulk_teacher
    except Exception:
        db.rollback()
        raise

@router.get('/teacher',status_code = 200)
def allteacher(db:Session = Depends(get_db)):

    statement = select(Teacher)
    qury = db.execute(statement).scalars().all()
    return qury
