from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from database import Base, engine
from routes import auth, employee
from exceptions import validation_exception_handler, http_exception_handler

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management Service")

app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)

app.include_router(auth.router)
app.include_router(employee.router)
    