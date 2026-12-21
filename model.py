from database import Base
from sqlalchemy import Column, String, Integer , Float , Boolean ,Numeric , ForeignKey
from sqlalchemy.orm import relationship 
from sqlalchemy import UniqueConstraint
class Student(Base):
    __tablename__="student"
    id = Column(Integer,primary_key=True,index = True)
    full_name = Column(String(50),nullable=False)
    cgpa = Column(Numeric (3,2),nullable = False)
    phone = Column(String(20),nullable = False)
    email= Column(String(100),unique = True , nullable=False)
    registration_no = Column(String(20),unique = True , nullable=False)
    is_active = Column(Boolean,default = True)
    enrollments = relationship(
        'Enrollment',
        back_populates = 'student'
    )

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer,primary_key=True,index = True)
    full_name = Column(String(100),nullable=False)
    phone = Column(String(100),nullable = False)
    email= Column(String(100),unique = True , nullable=False)
    employee_id = Column(Integer,unique = True , nullable=False)
    designation = Column(String(100),nullable=False)
    courses = relationship('Course',
                           back_populates = 'teacher')
    

class Course(Base):

    __tablename__ = 'courses'

    course_id =  Column(Integer,primary_key = True ,index = True)
    title = Column(String(100),nullable =False)
    course_code = Column(String(30),unique =True, nullable=False)
    credit_hrs = Column(Integer,nullable=False)
    department = Column(String(100),nullable=False)
    teacher_id = Column(Integer,ForeignKey('teachers.id'),
                        nullable = False)
    teacher = relationship(
        'Teacher',
        back_populates = "courses"
    )
    enrollments = relationship(
    'Enrollment',
    back_populates='course'
)
class Enrollment(Base):
    __tablename__ = 'enrollment'
    __table_args__ =(
        UniqueConstraint('student_id',
                         'course_id',
                         name = 'uq_student_course'),)
    id = Column(Integer ,
                primary_key =True ,
                index=True)
    
    student_id = Column(Integer,ForeignKey('student.id') , nullable = False)
    course_id = Column(Integer,ForeignKey('courses.course_id'),nullable = False)
    student = relationship(
        'Student',
        back_populates= "enrollments"
    )
    course = relationship(
        'Course',
        back_populates='enrollments'
    )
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