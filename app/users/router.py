from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.users.schemas import Token, UserCreate, UserResponse, UserUpdate
from app.users import service
from fastapi.security import OAuth2PasswordRequestForm
from app.core.auth import CurrentUser

router = APIRouter()

@router.get('', response_model=list[UserResponse])
def get_all_users(db: Annotated[Session, Depends(get_db)], current_user: CurrentUser):
    return service.get_all_users(db)

@router.get('/{id}',response_model=UserResponse)
def get_user_by_id(id:int, db: Annotated[Session, Depends(get_db)], current_user: CurrentUser):
    return service.get_user_by_id(id, db)

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[Session, Depends(get_db)]):
    return service.login_for_access_token(form_data, db)

@router.post("", 
          response_model=UserResponse,
          status_code=status.HTTP_201_CREATED)
def create_user(request: UserCreate, db: Annotated[Session, Depends(get_db)]): 
    return service.create_user(request, db)

@router.put("/{id}",response_model=UserResponse)
def update_user(id:int, request: UserUpdate, db: Annotated[Session, Depends(get_db)],  current_user: CurrentUser):
    return service.update_user(id, request, current_user, db)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int, current_user: CurrentUser, db: Annotated[Session, Depends(get_db)]):
    service.delete_user(id, current_user, db)
