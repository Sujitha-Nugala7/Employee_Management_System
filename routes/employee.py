from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from schemas.employee import EmployeeCreate, EmployeeUpdate
from schemas.response import APIResponse
from models.employee import Employee
import uuid
from datetime import date
from auth.dependencies import get_current_user

router = APIRouter(prefix="/api/employees", tags=["Employees"])

def generate_employee_code():
    
    return f"EMP-{str(uuid.uuid4())[:8].upper()}"


@router.post("/", status_code=201)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if db.query(Employee).filter(Employee.email == payload.email).first():
        raise HTTPException(status_code=400, detail={"error": "Employee email already exists"})

    # Validate required fields
    if not payload.name:
        raise HTTPException(status_code=422, detail={"error": "Employee name is required"})

    if not payload.email:
        raise HTTPException(status_code=422, detail={"error": "Employee email is required"})

    # Create unique employee code
    employee_code = generate_employee_code()
    join_date = date.today()

    # Create Employee instance with dynamic employee_code
    employee = Employee(employee_code=employee_code, date_joined=join_date, **payload.model_dump())

    db.add(employee)
    db.commit()
    db.refresh(employee)

    return {"success": True, "message": "Employee created successfully", "data": employee}

# List Employees 
@router.get("/")
def list_employees(
    page: int = Query(1, ge=1, description="Page number, minimum 1"),
    page_size: int = Query(10, ge=1, le=100, description="Number of employees per page (max 100)"),
    department: Optional[str] = Query(None, description="Filter by department"),
    role: Optional[str] = Query(None, description="Filter by role"),
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    query = db.query(Employee)
    if department:
        query = query.filter(Employee.department == department)
    if role:
        query = query.filter(Employee.role == role)

    total_records = query.count()
    total_pages = (total_records + page_size - 1) // page_size  
    employees = query.offset((page - 1) * page_size).limit(page_size).all()

    return {"success": True,
            "message": "Employees fetched successfully", 
            "data": employees, 
            "pagination": {
                "page": page,   
                "page_size": page_size, 
                "total_records": total_records,
                "total_pages": total_pages
                }
            }

# Fetch single Employee details based on employee code
@router.get("/{employee_id}")
def get_employee(employee_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    employee = db.query(Employee).filter(Employee.employee_code == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {"success": True, "message": "Employee fetched", "data": employee}

# Update Employee data
@router.put("/{employee_id}")
def update_employee(
    employee_id: str,
    payload: EmployeeUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    employee = db.query(Employee).filter(
        Employee.employee_code == employee_id
    ).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    update_data = payload.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)

    return {
        "success": True,
        "message": "Employee updated",
        "data": employee
    }


#Delete Employee records
@router.delete("/{employee_id}", status_code=204)
def delete_employee(employee_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    employee = db.query(Employee).filter(Employee.employee_code == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(employee)
    db.commit()
