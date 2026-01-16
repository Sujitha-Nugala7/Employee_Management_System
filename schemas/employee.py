from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from typing import Optional
from datetime import date, datetime

class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Employee name is required")
    email: EmailStr = Field(..., description="Valid email is required")

    department: Optional[str] = Field(None, description="Department of the employee")
    role: Optional[str] = Field(None, description="Role of the employee")

class EmployeeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, description="Employee name must be at least 1 character")
    department: Optional[str] = Field(None, description="Updated department of the employee")
    role: Optional[str] = Field(None, description="Updated role of the employee")
