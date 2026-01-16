from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.user import UserCreate, Token, Login
from schemas.response import APIResponse
from models.user import User
from utils.security import hash_password, verify_password
from auth.jwt import create_access_token, create_refresh_token, verify_token

router = APIRouter(prefix="/user", tags=["Auth"])

@router.post("/signup")
def signup(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail={"error": "Email already exists"})

    # Ensure all required fields are included
    if not payload.name:
        raise HTTPException(status_code=422, detail={"error": "Name is required"})

    if not payload.password:
        raise HTTPException(status_code=422, detail={"error": "Password is required"})

    user = User(
        name=payload.name,
        email=payload.email,
        hashed_password=hash_password(payload.password)
    )
    db.add(user)
    db.commit()

    return {"success": True, "message": "User created successfully"}

@router.post("/login", response_model=Token)
def login(payload: Login, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "access_token": create_access_token({"user_id": user.id}),
        "refresh_token": create_refresh_token({"user_id": user.id}),
        "token_type": "bearer"
    }

@router.post("/refresh")
def refresh(refresh_token: str, db: Session = Depends(get_db)):
    try:
        payload = verify_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid refresh token")

        # Ensure the user exists in the database
        user = db.query(User).filter(User.id == payload["user_id"]).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        return {
            "access_token": create_access_token({"user_id": payload["user_id"]})
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to refresh token")
