#pydantic schema for employee

from pydantic import BaseModel, EmailStr

class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    designation: str
    salary: float

class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    designation: str
    salary: float
    is_active: bool

    class Config:
        orm_mode = True


class EmployeeUpdate(BaseModel):
    name: str
    email: EmailStr
    designation: str
    salary:int
    