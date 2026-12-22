from database import Base
from sqlalchemy import Column, String, Integer , Float , Boolean ,Numeric , ForeignKey
from sqlalchemy.orm import relationship 
from sqlalchemy import UniqueConstraint


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer,
                primary_key=True,
                index = True)
    email = Column(String(100),
                   unique=True,
                   nullable = False)
    
    hashed_password = Column(String(255),
                             nullable = False)
    
    role = Column(String(20),
                  nullable = False)
    
    is_active = Column(Boolean,default = True,
                       nullable = False)


class Course(Base):

    __tablename__ = 'courses'

    course_id =  Column(Integer,primary_key = True ,index = True)
    title = Column(String(100),nullable =False)
    course_code = Column(String(30),unique =True, nullable=False)
    credit_hrs = Column(Integer,nullable=False)
    department = Column(String(100),nullable=False)
    enrollments = relationship(
    'Enrollment',
    back_populates='course'
)
class Enrollment(Base):
    __tablename__ = 'enrollment'

    id = Column(Integer ,
                primary_key =True ,
                index=True)
    
    student_id = Column(Integer,ForeignKey('student.id') , nullable = False)
    course_id = Column(Integer,ForeignKey('courses.course_id'),nullable = False)
    
    course = relationship(
        'Course',
        back_populates='enrollments'
    )
