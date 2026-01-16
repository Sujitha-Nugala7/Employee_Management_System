from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from typing import Optional
from datetime import date, datetime

class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr

    department: Optional[str] = None
    role: Optional[str] = None

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    role: Optional[str] = None
