
from fastapi import HTTPException, status
from sqlalchemy.orm import Session


from app.pokeapi import models, repository

from app.pokeapi.client import get_pokemon_name
from app.pokeapi.schemas import PokemonCreate, PokemonResponse
from app.users.service import get_user_by_id
from app.users.schemas import UserResponse


def get_all_pokemon_by_id_user(id:int, db: Session) -> list[PokemonResponse]:
    user: UserResponse = get_user_by_id(id, db)
    pokemonList = repository.find_all_by_id_user(id, db)
    pokemon_response_list: list[PokemonResponse] = []
    for pokemon in pokemonList:
        pokemon_name = get_pokemon_name(pokemon.pokemon_number)
        pokemon_response = PokemonResponse(
            id_user = user,
            id_pokemon=pokemon.id_pokemon,
            pokemon_number=pokemon.pokemon_number,
            pokemon_name=pokemon_name,
        )
        pokemon_response_list.append(pokemon_response)
    return pokemon_response_list

def get_pokemon_by_id(id:int, db: Session) -> PokemonResponse:
    user: UserResponse = get_user_by_id(id, db)
    pokemon = repository.find_by_id(id, db)
    if not pokemon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not found the pokemon"
        )
    pokemon_name = get_pokemon_name(pokemon.pokemon_number)
    pokemon_response = PokemonResponse(
        id_user = user,
        id_pokemon=pokemon.id_pokemon,
        pokemon_number=pokemon.pokemon_number,
        pokemon_name=pokemon_name,
    )
    return pokemon_response

def create_pokemon(id:int, pokemon: PokemonCreate, db: Session) -> PokemonResponse:
    user: UserResponse = get_user_by_id(id, db)
    pokemon_name = get_pokemon_name(pokemon.pokemon_number)
    new_pokemon = models.Pokemon(
        pokemon_number = pokemon.pokemon_number,
        id_user = id
    )
    db.add(new_pokemon)
    db.commit()
    db.refresh(new_pokemon)
    new_pokemon_response = PokemonResponse(
        id_user = user,
        id_pokemon= new_pokemon.id_pokemon,
        pokemon_number= new_pokemon.pokemon_number,
        pokemon_name= pokemon_name
    )
    return new_pokemon_response

# def update_user(user_id:int, user_update: UserUpdate, current_user: CurrentUser, db:Session):
#     if user_id != current_user.id_user:
#         raise HTTPException(
#             status_code=status.HTTP_403_FORBIDDEN,
#             detail="Not authorized to update this user",
#         )
#     user = repository.find_by_id(user_id, db)
#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="User not found",
#         )
#     if (
#         user_update.email is not None
#         and user_update.email.lower() != user.email.lower()
#     ):
#         existing_email = repository.find_by_email(user_update.email, db)
            
        
#         if existing_email:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="Email already registered",
#             )

#     if user_update.email is not None:
#         user.email = user_update.email.lower()

#     db.commit()
#     db.refresh(user)
#     return user


# def delete_user(user_id:int, current_user:CurrentUser, db:Session):
#     if user_id != current_user.id_user:
#         raise HTTPException(
#             status_code=status.HTTP_403_FORBIDDEN,
#             detail="Not authorized to delete this user",
#         )

#     user = repository.find_by_id(user_id, db)
#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="User not found",
#         )

#     db.delete(user)
#     db.commit()
