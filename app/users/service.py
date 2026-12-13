

from datetime import timedelta

from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session


from app.users import models, repository

from app.core.auth import CurrentUser, create_access_token, hash_password, settings, verify_password
from app.users.schemas import Token, UserCreate, UserResponse, UserUpdate


def get_all_users(db: Session):
    return repository.find_all(db)

def get_user_by_id(id:int, db: Session) -> UserResponse:
    user = repository.find_by_id(id, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not found the user"
        )
    return UserResponse.model_validate(user)

def create_user(user: UserCreate, db: Session):
    existing_user = repository.find_by_email(user.email, db)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists",
        )
    new_user = models.User(
        name = user.name,
        email = user.email.lower(),
        password = hash_password(user.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def update_user(user_id:int, user_update: UserUpdate, current_user: CurrentUser, db:Session):
    if user_id != current_user.id_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this user",
        )
    user = repository.find_by_id(user_id, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    if (
        user_update.email is not None
        and user_update.email.lower() != user.email.lower()
    ):
        existing_email = repository.find_by_email(user_update.email, db)
            
        
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

    if user_update.email is not None:
        user.email = user_update.email.lower()

    db.commit()
    db.refresh(user)
    return user


def delete_user(user_id:int, current_user:CurrentUser, db:Session):
    if user_id != current_user.id_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this user",
        )

    user = repository.find_by_id(user_id, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    db.delete(user)
    db.commit()

    

def login_for_access_token(form_data: OAuth2PasswordRequestForm , db: Session):
    # Look up user by email (case-insensitive)
    # Note: OAuth2PasswordRequestForm uses "username" field, but we treat it as email
    user = repository.find_user_by_form_data(form_data, db)

    # Verify user exists and password is correct
    # Don't reveal which one failed (security best practice)
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token with user id as subject
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": str(user.id_user)},
        expires_delta=access_token_expires,
    )
    return Token(access_token=access_token, token_type="bearer")