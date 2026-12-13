import httpx
from functools import lru_cache
from fastapi import HTTPException, status

POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon"

@lru_cache(maxsize=1025)  # evita repetir llamadas para el mismo número
def get_pokemon_name(pokemon_number: int) -> str:
    try:
        response = httpx.get(f"{POKEAPI_URL}/{pokemon_number}", timeout=5.0)
    except httpx.RequestError:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="No se pudo conectar con PokeAPI",
        )

    if response.status_code == 404:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No existe un pokémon con el número {pokemon_number}",
        )
    if response.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Error al consultar PokeAPI",
        )

    return response.json()["name"]