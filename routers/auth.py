from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from auth import get_current_user
from database import get_db

from schemas.user import UserCreate, Token, ChangePassword

from model import User

from auth import (
    verify_password,
    create_access_token,
    hash_password
)

from permissions import require_admin


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == form_data.username
    ).first()


    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not user.active:
        raise HTTPException(
            status_code=403,
            detail="Account is disabled"
        )    


    if not verify_password(
        form_data.password,
        user.hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )


    token = create_access_token(
        {
            "sub": user.username,
            "role": user.role,
            "mustChange": user.mustChange
        }
    )


    return {
        "access_token": token,
        "token_type": "bearer",
        "role": user.role,
        "mustChange": user.mustChange        
    }



@router.post("/register")
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):

    existing_user = db.query(User).filter(
        User.username == user_data.username
    ).first()


    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )


    new_user = User(
        username=user_data.username,
        fullName=user_data.fullName,
        role=user_data.role,
        hash=hash_password(user_data.password),
        active=True,
        mustChange=True
    )


    db.add(new_user)
    db.commit()
    db.refresh(new_user)


    return {
        "message": "User created successfully",
        "username": new_user.username,
        "role": new_user.role
    }



@router.post("/change-password")
def change_password(
    data: ChangePassword,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not verify_password(
        data.old_password,
        current_user.hash
    ):
        raise HTTPException(
            status_code=400,
            detail="Old password is incorrect"
        )


    current_user.hash = hash_password(
        data.new_password
    )

    current_user.mustChange = False


    db.commit()
    db.refresh(current_user)


    return {
        "message": "Password changed successfully"
    }