from sqlalchemy import (Column, Integer, String)
from db import Base

class userModel(Base):
    __tablename__ = "user_Table",
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    designation = Column(String, nullable=False)

class registerModel(Base):
    __tablename__ = "register"
    id= Column(Integer, primary_key = True)
    name= Column(String, nullable=False)
    username= Column(String, nullable=False)
    email= Column(String, nullable=False)
    hash_password= Column(String, nullable=False)
