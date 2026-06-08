from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from schemas.auth import RegisterRequest, RegisterResponse, TokenResponse
from services.auth_service import register_user, login_user
from database import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=RegisterResponse)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    try:
        if request.role is None:
            user = register_user(
                db,
                request.email,
                request.password,
                role_id=2,
            )
        else:
            user = register_user(
                db,
                request.email,
                request.password,
                role_name=request.role,
            )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return {"message": "User registered successfully", "user": user}

@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # OAuth2PasswordRequestForm provides 'username' and 'password' form fields
    result = login_user(db, form_data.username, form_data.password)
    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return result