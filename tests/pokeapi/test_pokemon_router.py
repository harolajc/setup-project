from fastapi.testclient import TestClient
import respx
import httpx

def test_get_pokemon_user_not_found(client: TestClient, auth_headers:dict[str, str]):
    res = client.get("api/pokeapi/99", headers=auth_headers)
    assert res.status_code == 404

def test_get_pokemon_user_empty(client: TestClient, auth_headers:dict[str, str]):
    res = client.get("api/pokeapi/user/1", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.json()) == 0

@respx.mock
def test_create_pokemon(client: TestClient, auth_headers: dict[str, str]) -> None:
    respx.get("https://pokeapi.co/api/v2/pokemon/25").mock(
        return_value=httpx.Response(200, json={"id": 25, "name": "harold"})
    )

    res = client.post("/api/pokeapi/1", json={"pokemon_number": 25}, headers=auth_headers)

    assert res.status_code == 201
    assert res.json()["pokemon_name"] == "harold"
    assert res.json()["pokemon_number"] == 25
    assert res.json()["id_pokemon"] == 1
    assert res.json()["id_user"]["name"] == "Test"

@respx.mock
def test_get_pokemon_by_user_id(client: TestClient, auth_headers: dict[str, str]) -> None:
    respx.get("https://pokeapi.co/api/v2/pokemon/25").mock(
        return_value=httpx.Response(200, json={"id": 25, "name": "harold"})
    )

    client.post("/api/pokeapi/1", json={"pokemon_number": 25}, headers=auth_headers)
    res = client.get("/api/pokeapi/user/1", headers=auth_headers)

    assert res.status_code == 200
    assert res.json()[0]["pokemon_name"] == "harold"
    assert res.json()[0]["pokemon_number"] == 25
    assert res.json()[0]["id_pokemon"] == 1
    assert res.json()[0]["id_user"]["name"] == "Test"
