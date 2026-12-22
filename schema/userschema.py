from pydantic import BaseModel , ConfigDict, EmailStr


class User_create(BaseModel):

    email : EmailStr
    password : str 
    model_config  = ConfigDict(from_attribute=True)
class User_response(BaseModel):

    id : int 
    email : EmailStr
    role : str
    is_active : bool
    model_config  = ConfigDict(from_attribute=True)

class User_login(BaseModel):

    email : EmailStr
    password : str

