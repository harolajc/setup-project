from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, Integer, String#, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column#, relationship

from database import Base


class Form(Base):
    __tablename__ = "tbl_form"

    id_form: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), unique=False, nullable=False)
    role: Mapped[str] = mapped_column(String(50), unique=False, nullable=False)
    company: Mapped[str] = mapped_column(String(50), unique=False, nullable=False)
    mail: Mapped[str] = mapped_column(String(50), unique=False, nullable=False)
    number: Mapped[str] = mapped_column(String(10), primary_key=True, index=True)
    question_id: Mapped[str] = mapped_column(String(50), unique=False, nullable=False)
    text: Mapped[str] = mapped_column(String(250), unique=False, nullable=False)
    date_created: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
    )

#     import os




# from datetime import UTC, datetime
# from typing import Annotated

# from fastapi import Depends, FastAPI, HTTPException, status
# from fastapi.middleware.cors import CORSMiddleware
# from sqlalchemy.orm import Session
# from database import get_db
# import models
# from schemas import FormResponse, FormRequest
# app = FastAPI()

# origins = [
#     "http://20.120.21.43:80" #despliegue azure
#     # "http://localhost:4200" # local

# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# @app.get("/api/form/get-all", response_model=list[FormResponse])
# def getAllForm(): # type: ignore
#     return formList  # type: ignore

# @app.get("/api/form/get/{id}", response_model=FormResponse)
# def getFormById(id:int):  # type: ignore
#     for form in formList["words"]:  # type: ignore
#         if form["index"] == id:
#             return form  # type: ignore
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="No data found with this ID")

# @app.post("/api/form/create", 
#           response_model=FormResponse,
#           status_code=status.HTTP_201_CREATED)
# def createForm(request: FormRequest, db: Annotated[Session, Depends(get_db)]): 
#     newform = models.Form(
#         name = request.name,
#         role = request.role,
#         company = request.company,
#         mail = request.mail,
#         number = request.number,
#         question_id = request.question_id,
#         text = request.text,
#         date_created = datetime.now(UTC),
#     )
#     db.add(newform)
#     db.commit()
#     db.refresh(newform)
#     return newform