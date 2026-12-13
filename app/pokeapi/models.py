from __future__ import annotations

from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base



class Pokemon(Base):
    __tablename__ = "tbl_pokemon"

    id_pokemon: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    pokemon_number: Mapped[int]
    id_user: Mapped[int] = mapped_column(ForeignKey("tbl_user.id_user"), nullable=False, index=True)
