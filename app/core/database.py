import os
from dotenv import load_dotenv
# from sqlalchemy import create_engine
# from sqlalchemy import create_engine
# from sqlalchemy.engine import URL
# from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()
USER = os.getenv("SQLSERVER_USER")
PASS = os.getenv("SQLSERVER_PASS")
HOST = os.getenv("SQLSERVER_HOST")
DB   = os.getenv("SQLSERVER_DB")


SQLALCHEMY_DATABASE_URL = URL.create(
    "mssql+pyodbc",
    username=USER,
    password=PASS,
    host=HOST,          # o "localhost\\SQLEXPRESS" si usas Express
    database=DB,
    query={
        "driver": os.getenv("SQLSERVER_DRIVER"),
        "TrustServerCertificate": "yes",
    },
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base (DeclarativeBase):
    pass
def get_db():
    with SessionLocal() as db:
        yield db
