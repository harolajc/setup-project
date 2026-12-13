from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.users import models


def find_all(db: Session) -> list[models.User]:
    return list(db.execute(select(models.User)).scalars().all())

def find_by_id(id:int, db: Session) -> models.User | None:
    return db.execute(select(models.User).where(models.User.id_user == id)).scalars().first()

def find_by_email(email: str, db: Session) -> models.User | None:
    return db.execute(select(models.User).where(models.User.email == email)).scalars().first()

def find_user_by_form_data(form_data: OAuth2PasswordRequestForm, db: Session) -> models.User | None:
    return db.execute(select(models.User).where(func.lower(models.User.email) == form_data.username.lower())).scalars().first()