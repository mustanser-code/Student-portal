from pydantic import BaseModel , ConfigDict
class StudentCreate(BaseModel):

    full_name : str
    cgpa : float 
    phone : str
    email : str
    registration_no : str

model_config = ConfigDict (from_attributes = True)
class TeacherCreate(BaseModel):

    full_name  : str
    phone : str
    email : str
    employee_id : int 
    designation : str
model_config = ConfigDict (from_attributes = True)