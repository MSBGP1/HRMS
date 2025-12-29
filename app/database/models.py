#here we are putting the tables


from sqlalchemy import Column, Integer, String, Boolean, Float
from app.database import Base

class HR(Base):
    __tablename__ = "hr"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String , nullable=False)

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    designation = Column(String, nullable=False)
    salary = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)
    