#here we are creating an router/endpoint for HR

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas import HRCreate , HRLogin
from app.database import HR
from app.database import SessionLocal

from app.core import verify_password , creating_token , hash_password

router = APIRouter(prefix="/hr", tags=["HR"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_hr(hr: HRCreate):
    db = SessionLocal()
    try:
        existing_hr = db.query(HR).first()
        if existing_hr:
            raise HTTPException(
                status_code=400,
                detail="HR exists already, only 1 HR allowed"
            )

        hashed_pw = hash_password(hr.password)
        new_hr = HR(username=hr.username, hashed_password=hashed_pw)
        db.add(new_hr)
        db.commit()
        db.refresh(new_hr)

        return {
            "New HR id": new_hr.id,
            "New HR username": new_hr.username
        }
    finally:
        db.close()


@router.post("/login")
def hr_login(hr:HRLogin):
    db = SessionLocal()
    
    try:
        hr_user = db.query(HR).filter(HR.username==hr.username).first()
        
        if hr_user is None:
            raise HTTPException (status_code = 401 , detail = "invalid credentials")
        
        if not verify_password(hr.password , hr_user.hashed_password):
            raise HTTPException (status_code=401 , detail = "invalid credentials")
        
        return {"access token " : creating_token({"id" : str(hr_user.id)}),
                "token type" : "bearer"
                }
        
    finally:
        db.close()
        