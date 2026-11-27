from fastapi import FastAPI, APIRouter
from app.users import router as users
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
router = APIRouter()

router.include_router(users.router, prefix='/api/v1/users', tags=['users'])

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

@app.get('v1/user/get-all')
def getAllUsers():
    pass