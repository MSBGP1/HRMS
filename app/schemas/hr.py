#pydantic schema for HR

from pydantic import BaseModel

class HRCreate(BaseModel):
    username: str
    password : str


class HRLogin(BaseModel):
    username:str
    password:str