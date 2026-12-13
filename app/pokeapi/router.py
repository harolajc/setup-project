from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.pokeapi.schemas import PokemonCreate, PokemonResponse
from app.pokeapi import service

router = APIRouter()

@router.get('/user/{id}', response_model=list[PokemonResponse])
def get_all_pokemon_by_id_user(id:int, db: Annotated[Session, Depends(get_db)]):
    return service.get_all_pokemon_by_id_user(id, db)

@router.get('/{id}',response_model=PokemonResponse)
def get_pokemon_by_id(id:int, db: Annotated[Session, Depends(get_db)]):
    return service.get_pokemon_by_id(id, db)

@router.post("/{id}", response_model=PokemonResponse, status_code=status.HTTP_201_CREATED)
def create_pokemon(id:int, request: PokemonCreate, db: Annotated[Session, Depends(get_db)]): 
    return service.create_pokemon(id, request, db)

# @router.put("/{id}",response_model=UserResponse)
# def update_user(id:int, request: UserUpdate, db: Annotated[Session, Depends(get_db)],  current_user: CurrentUser):
#     return service.update_user(id, request, current_user, db)


# @router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_user(id: int, current_user: CurrentUser, db: Annotated[Session, Depends(get_db)]):
#     service.delete_user(id, current_user, db)
