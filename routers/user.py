from fastapi import APIRouter , HTTPException , Depends , status 
from sqlalchemy import select 
from sqlalchemy.orm import Session 
from sqlalchemy.exc import SQLAlchemyError
from database import get_db

from model import User

from schema.userschema  import User_create , User_response , User_login

from security import hashing , verifying

router = APIRouter()

# @router.post('/newuser',
#              status_code = status.HTTP_201_CREATED,
#              response_model = User_response
#              )

# def adduser( user : User_create , 
#             db: Session = Depends(get_db)):
#     is_exist = db.scalar(select(User).where(User.email == user.email))
#     if is_exist:
#         raise HTTPException(
#             status_code = status.HTTP_409_CONFLICT,
#             detail = "email already Register"
#         )
    
#     new_user = User (
#         email = user.email ,
#         hashed_password = hashing(user.password),
#         role = user.role)

#     try:
#           db.add(new_user)
#           db.commit()
#           db.refresh(new_user)
#           return new_user
#     except SQLAlchemyError:
#          db.rollback()

#          raise HTTPException(
#               status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
#               detail = 'Database Internal error'
#          )
#     return new_user


@router.post('/register' , status_code = status.HTTP_201_CREATED,
             response_model = User_response)

def registration(user : User_create ,
                 db: Session = Depends(get_db)):

    new_user = User(email = user.email ,
                    hashed_password = hashing(user.password),
                    role = 'student')
    is_exist =  db.scalar(select(User).where(User.email == user.email))
    if is_exist:
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = 'Email Already exist'
        )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail = 'Internal Server Error'
        )


@router.post('/login',
             status_code = status.HTTP_200_OK)

def login(input : User_login ,
               db :Session = Depends(get_db)):

    user_get = db.scalar(select(User).where(User.email == input.email))
    if not user_get:
        raise HTTPException (
            status_code = 401,
            detail = 'Invalid Email'
        )
    if not verifying(input.password , user_get.hashed_password):

        raise HTTPException(
            status_code = 401,
            detail = 'invalid password'
        )
    return {'message':'login succesfully'}
