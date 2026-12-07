from model import Teacher
from fastapi import APIRouter , HTTPException , Depends
from schema import TeacherCreate 
from sqlalchemy.orm import Session 
from sqlalchemy import select 
from database import get_db 


router = APIRouter()

@router.post("/teacher")

def newteacher(teacher: TeacherCreate, 
               db : Session = Depends(get_db)):

    new_teacher = Teacher(**teacher.model_dump())
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher

@router.get('/teacher/{id}')
def get_by_id(id : int , 
              db:Session = Depends(get_db)):

    #retriveing teacher whoes id is 4
    st = select(Teacher).where(Teacher.id == id )
    result = db.execute(st).scalars().all()
    if result is None:
        raise HTTPException(
            status_code = 404 , 
            detail = "Not Found"
        )
    return result

@router.delete('/teacher/{id}')
def deleteteacher(id : int , 
                  db: Session = Depends(get_db)):

    data = db.get(Teacher, id)

    if data is None:
        raise HTTPException(
            status_code  = 404,
            detail = "not found"
        )
    db.delete(data)
    db.commit()
    return {"Message ": "Delete Teacher"}
@router.put('/teacher/{id}')
def updateStudent(id : int ,
                  tec : TeacherCreate,
                  db:Session = Depends(get_db)):

    result = db.get(Teacher,id)

    if result is None:
        raise HTTPException(
            status_code = 404,
            detail = "Not Found"
        )

    update_data = tec.model_dump(exclude_unset=True)
    for k,v in update_data.items():
        setattr(result ,k,v)

    db.commit ()

    return {'message':'Update done'}

