from fastapi import APIRouter

router = APIRouter()

@router.get('/get-all')
def getAllUsers():
    pass