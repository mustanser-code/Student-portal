from pydantic import BaseModel , ConfigDict , Field ,EmailStr
from decimal import Decimal
class StudentBase(BaseModel):

    full_name: str = Field (min_length = 3 , max_length = 50 )
    cgpa : Decimal = Field (ge = 0 ,
                            le = 10,
                            max_digits = 3,
                            decimal_places=2)
    phone : str = Field (min_length = 4, max_length = 18)
    email : EmailStr 
    registration_no : str = Field(min_length  = 3, max_length = 20)

class StudentCreate(StudentBase):
    pass
class StudenUpdate(BaseModel):

    
    fullname : str | None = None
    cgpa : Decimal | None = None
    phone: str | None = None
    email : str | None = None
    registration_no : str | None = None


class responseCreate(StudentBase):

    id : int | None
    is_active : bool | None
    model_config = ConfigDict(fromattribute= True)
print("succesfulyy done")