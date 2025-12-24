from fastapi import FastAPI , HTTPException , status
from pydantic import BaseModel
from sqlalchemy import create_engine , text , Column , Integer , String
from sqlalchemy.orm import sessionmaker , declarative_base

DATABASE_URL = "postgresql+psycopg2://postgres:iamrich%40123@localhost:5432/com3"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

app = FastAPI()

class HR_create(BaseModel):
    username : str
    
    
class HR(Base):
    __tablename__ = "hr"
    
    id = Column(Integer , primary_key=True , index=True)
    username = Column(String , unique=True , nullable=False)
    
    
Base.metadata.create_all(bind=engine)


@app.post("/hr",status_code=status.HTTP_201_CREATED)
def HR_create(hr:HR_create):
    db = SessionLocal()
    try:
        existing_hr = db.query(HR).first()
        if existing_hr:
            raise HTTPException(
                status_code = 400,
                detail = "HR exists already ,i.e. only 1 HR allowed"
            )
        
        new_hr = HR(username=hr.username)
        db.add(new_hr)
        db.commit()
        db.refresh(new_hr)
        
        return {
            "New HR id" : new_hr.id,
            "New HR username" : new_hr.username
        }
        
    except Exception as e:
        db.rollback()
        raise e
        
    finally:
        db.close()
    
@app.get("/db-check")
def dbCheck():
    try:
        db = SessionLocal()
        db.execute(text("Select 1"))
        return {"status" : "Database Connected Successfully!"}
    except Exception as e:
        return {"error" : str(e)}
    
    finally:
        db.close()
