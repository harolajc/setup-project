import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db

engine = create_engine(
    "sqlite://",                          # SQLite en memoria
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,                 # misma conexión para toda la prueba
)
TestingSession = sessionmaker(bind=engine, autoflush=False)


@pytest.fixture
def db():
    Base.metadata.create_all(engine)      # tablas nuevas en cada test
    with TestingSession() as session:
        yield session
    Base.metadata.drop_all(engine)


@pytest.fixture
def client(db: Session):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def auth_headers(client: TestClient):
    res = client.post("/api/users", json={
        "name": "Test", "email": "test@example.com", "password": "Clave1234*"
    })
    res = client.post("/api/users/token", data={
        "username": "test@example.com", "password": "Clave1234*"
    })
    return {"Authorization": f"Bearer {res.json()['access_token']}"}