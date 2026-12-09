from database import Base
from sqlalchemy import Column, String, Integer , Float , Boolean ,Numeric

class Student(Base):
    __tablename__="student"
    id = Column(Integer,primary_key=True,index = True)
    full_name = Column(String(50),nullable=False)
    cgpa = Column(Numeric (3,2),nullable = False)
    phone = Column(String(20),nullable = False)
    email= Column(String(100),unique = True , nullable=False)
    registration_no = Column(String(20),unique = True , nullable=False)
    is_active = Column(Boolean,default = True)

class Teacher(Base):
    __tablename__ = "teacher"

    id = Column(Integer,primary_key=True,index = True)
    full_name = Column(String(100),nullable=False)
    phone = Column(String(100),nullable = False)
    email= Column(String(100),unique = True , nullable=False)
    employee_id = Column(Integer,unique = True , nullable=False)
    designation = Column(String(100),nullable=False)

class Course(Base):

    __tablename__ = 'courses'

    course_id =  Column(Integer,primary_key = True ,index = True)
    title = Column(String(100),nullable =False)
    course_code = Column(String(30),unique =True, nullable=False)
    credit_hrs = Column(Integer,nullable=False)
    department = Column(String(100),nullable=False)

class Enrollment(Base):
    __tablename__ = 'enrollment'

    id = Column(Integer , primary_key =True , index=True)
    student_id = Column(Integer, nullable = False)
    teacher_id = Column(Integer,  nullable = False)
