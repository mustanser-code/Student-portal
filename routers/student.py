from fastapi import APIRouter ,HTTPException , Depends , status 
from database import engine , Sessionlocal , get_db 
from sqlalchemy.orm import Session  
from sqlalchemy import select
from model import Student
from schema import StudentCreate

router = APIRouter()

@router.post('/student',status_code = 201)
def newstudent(std :StudentCreate,
               db:Session = Depends (get_db)):

    newstudent = Student(**std.model_dump())

    try:
        db.add(newstudent)
        db.commit()
        db.refresh(newstudent)
        return newstudent

    except Exception:
        db.rollback()

# @router.post('/student/bulk',status_code = 201)
# def bulkinsertion (std: list[StudentCreate],
#                    db:Session = Depends(get_db)):

#     new_variable = [
#         Student(**students.model_dump())
#         for students in std
#     ]

#     try:
#         db.add_all(new_variable)
#         db.commit()
#         return new_variable
    
#     except Exception:
#         db.close()
#         raise




@router.get('/student')
def getstudent(db:Session = Depends(get_db)):

    statement = select(Student)
    query = db.execute(statement).scalars().all()
    return query

@router.delete('/student/{id}')
def deletebyid(id : int , 
               db:Session = Depends(get_db)):

    data = db.get(Student , id)
    if data is None:
        raise HTTPException(
            status_code = 404,
            detail = "Not Found"
        )
    db.delete(data)
    db.commit()
    return {"Message: ", "Student Delete"}
@router.get('/student/{id}')
def getbyid(id : int ,
            db:Session = Depends(get_db)):

    data  = db.get(Student , id)
    if data is None:
        raise HTTPException (
            status_code = 404 , 
            detail = "Not Found"
        )
    return data

