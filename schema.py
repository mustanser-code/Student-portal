from pydantic import BaseModel

class StudentCreate(BaseModel):

    full_name : str
    cgpa : float 
    phone : int
    email : str
    registration_no : int

class TeacherCreate(BaseModel):

    full_name  : str
    phone : int
    email : str
    employee_id : int 
    designation : str

