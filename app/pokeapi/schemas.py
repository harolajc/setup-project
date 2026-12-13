from pydantic import BaseModel, ConfigDict, Field
from app.users.schemas import UserResponse


class PokemonBase(BaseModel):
    pass


class PokemonCreate(PokemonBase):
    pokemon_number: int

class PokemonResponse(PokemonBase):
    model_config = ConfigDict(from_attributes=True)
    id_user: UserResponse
    id_pokemon: int
    pokemon_number: int
    pokemon_name: str = Field(min_length=1, max_length=100)

class PokemonListResponse(PokemonBase):
    model_config = ConfigDict(from_attributes=True)
    id_user: int
    pokemon_list: list[PokemonResponse]
