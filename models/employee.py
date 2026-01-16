from sqlalchemy import Column, Integer, String, Date, DateTime, Enum, ForeignKey
from sqlalchemy.sql import func
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    employee_code = Column(String, unique=True, index=True, nullable=False)

    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)

    department = Column(String, nullable=True)
    role = Column(String, nullable=True)

    date_joined = Column(
        Date,
        nullable=False,
        server_default=func.current_date()
    )