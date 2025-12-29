#employee endpoint

from fastapi import APIRouter, Depends, status , HTTPException
from typing import List
from sqlalchemy.orm import Session

from app.schemas import EmployeeCreate, EmployeeResponse , EmployeeUpdate
from app.database import Employee
from app.database import get_db


router = APIRouter(prefix="/employees", tags=["Employees"])




#to get all of the employees
@router.get("/", response_model=List[EmployeeResponse])
def get_all_employees(db:Session=Depends(get_db)):
    employees=db.query(Employee).filter(Employee.is_active==True).all()
    return employees


#to post new employees
@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    existing_employee = db.query(Employee).filter(Employee.email==employee.email).first()
    
    if existing_employee:
        raise HTTPException (status_code=400 , detail="Employee with this email already present")
    
    
    db_employee = Employee(
        name=employee.name,
        email=employee.email,
        designation=employee.designation,
        salary=employee.salary
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


#to get employys via their ids
@router.get("{/employees_id}",response_model=EmployeeResponse)
def get_employee_by_id(employee_id:int , db : Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id==employee_id).first()
    
    if not employee:
        raise HTTPException(status_code=404 , detail = "Employee Not Found")
    
    return employee


#to update an employee,,,but is_active not included because...it'll be a soft delete in delete endpoint
@router.put("{/employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id:int,
    employee : EmployeeUpdate,
    db : Session=Depends(get_db)
):
    db_employee = db.query(Employee).filter(Employee.id==employee_id).first()
    
    if not db_employee:
        raise HTTPException (status_code=404 , detail = "Employee not found")
    
    db_employee.name = employee.name
    db_employee.designation = employee.designation
    db_employee.email = employee.email
    db_employee.salary = employee.salary
    
    db.commit()
    db.refresh(db_employee)
    
    return db_employee


#here we will do a soft delete , no hard delete because this will delete the history completely and we want history for audits,,,,,in soft delete
#we will simply turn the bool values of is_active = False from True

@router.delete("{/employee_id}",status_code=204)
def delete_employee(employee_id:int , db:Session=Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id==employee_id).first()
    
    if not employee:
        raise HTTPException(status_code=404 , detail= "Employee not found")
    
    employee.is_active=False
    db.commit()

