from sqlalchemy import select
from sqlalchemy.orm import Session
from app.pokeapi import models


# def find_all(db: Session) -> list[models.PokeAPI]:
#     return list(db.execute(select(models.PokeAPI)).scalars().all())

def find_by_id(id:int, db: Session) -> models.Pokemon | None:
    return db.execute(select(models.Pokemon).where(models.Pokemon.id_pokemon == id)).scalars().first()

def find_all_by_id_user(id:int, db: Session) -> list[models.Pokemon]:
    return list(db.execute(select(models.Pokemon).where(models.Pokemon.id_user == id)).scalars().all())