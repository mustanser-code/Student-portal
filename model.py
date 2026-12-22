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


