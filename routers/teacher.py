from fastapi import APIRouter ,Depends  ,HTTPException 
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
@router.get('/teacher/{id}')
def getteacherbyid(id : int , 
                   db: Session = Depends(get_db)):

    data = db.get(Teacher,id)

    if data is None:
        raise HTTPException (
            status_code = 404,
            detail = "Not Found"
        )
    return data

@router.delete('/teacher/{id}')
def deletebyid(id : int ,
               db:Session = Depends(get_db)):

    data = db.get(Teacher,id)
    if data is None:
        raise HTTPException(
            status_code = 404,
            detail = "Not Found"
        )
    db.delete(data)
    db.commit()
    return{
        'Message':f'Teacher deleted by id {id}'
    }

@router.get('/teacher',status_code = 200)
def allteacher(db:Session = Depends(get_db)):

    statement = select(Teacher)
    qury = db.execute(statement).scalars().all()
    return qury
