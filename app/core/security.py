#here we are going to write a code for authentication and hashing

from passlib.context import CryptContext
from jose import jwt 
from datetime import datetime , timedelta

pwd_context = CryptContext(schemes=["bcrypt"] , deprecated="auto")

def hash_password(password:str)->str:
    return pwd_context.hash(password[:72])

def verify_password(plain_password , hashed_password) -> bool:
    return pwd_context.verify(plain_password , hashed_password)

secret_key = "ABCD"
algorithm = "HS256"
expiry = 60


def creating_token(data:dict):
    toEncode = data.copy()
    expire = datetime.utc()+timedelta(minutes=expiry)
    toEncode.update(expire)
    token = jwt.encode(toEncode,secret_key,expiry)
    return token

