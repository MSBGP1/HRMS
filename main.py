from fastapi import FastAPI , HTTPException , status , Depends
from pydantic import BaseModel , EmailStr
from sqlalchemy import create_engine , text , Column , Integer , String , Boolean , Float
from sqlalchemy.orm import sessionmaker , declarative_base , Session



#database configurations-----------------------------------

DATABASE_URL = "postgresql+psycopg2://postgres:iamrich%40123@localhost:5432/com3"

engine = create_engine(DATABASE_URL , echo=True)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False)

Base = declarative_base()

#database configurations----------------------------------




#fastapi object
app = FastAPI()




#request modelling
class HR_create(BaseModel):
    username : str
    
    
    
#pydantic schema for employee create
class EmployeeCreate(BaseModel):
    name : str
    email : EmailStr
    designation : str
    salary : float
    
    
#pydantic schema for employee response

class EmployeeResponse(BaseModel):
    id : int
    name : str
    email : EmailStr
    designation : str
    salary : float
    is_active : bool
    
    class config:
        orm_mode = True
    
    
    
#database's tables
class HR(Base):
    __tablename__ = "hr"
    
    id = Column(Integer , primary_key=True , index=True)
    username = Column(String , unique=True , nullable=False)
    
    
class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False)
    email = Column(String , unique=True , nullable=False , index=True)
    designation = Column(String , nullable=False)
    salary = Column(Float, nullable=False)
    is_active = Column(Boolean , default=True)
    

#database dependency------
def get_db():
    db = SessionLocal()
    try:
        yield db
    
    finally:
        db.close()
    
#create all tables----------- 
Base.metadata.create_all(bind=engine)



#HR endpoint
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
        
        

#employee endpoint


@app.post("/employees",response_model=EmployeeResponse , status_code=201)
def create_employee(employee:EmployeeCreate , db : Session=Depends(get_db)):
    db_employee = Employee(
        name = employee.name,
        email = employee.email,
        designation = employee.designation,
        salary = employee.salary
    )
    
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    
    return db_employee
    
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
