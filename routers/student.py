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


@router.patch("/student/{student_id}")
def update_student(
    student_id: int,
    Std: StudentCreate,
    db: Session = Depends(get_db)
):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    update_data = Std.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student
@router.patch("/student{student_id}")
def student_update(student_id : int , 
                   std: StudentCreate,
                   db:Session = Depends(get_db)):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code = 404, 
            detail = "Not Found"
        )
    update_student = std.model_dump(exclude_unset=True)

    for k , v in update_student.items():
        setattr(student,k,v)

    db.commit()
    db.refresh(student)

    return student
