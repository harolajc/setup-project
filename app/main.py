from fastapi import Depends, FastAPI, APIRouter
from app.core.auth import get_current_user
from app.users import router as users
from app.pokeapi import router as pokeapi
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
router = APIRouter()

origins = [
    # "http://20.120.21.43:80" #despliegue azure
    "http://localhost:4200" # local

]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix='/api/users', tags=['users'])
app.include_router(pokeapi.router, prefix='/api/pokeapi', tags=['pokeapi'], dependencies=[Depends(get_current_user)])
# app.include_router(new.router, prefix='/api/users', tags=['new'], dependencies=[Depends(get_current_user)])
