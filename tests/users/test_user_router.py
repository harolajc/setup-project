from fastapi.testclient import TestClient


def test_create_user(client: TestClient):
    res = client.post("/api/users", json={
        "name": "Ana", "email": "harold@example.com", "password": "Clave1234*"
    })
    assert res.status_code == 201
    assert res.json()["email"] == "harold@example.com"
    assert "password" not in res.json()


def test_get_users_requires_token(client: TestClient):
    res = client.get("/api/users")
    assert res.status_code == 401


def test_get_users_with_token(client: TestClient, auth_headers: dict[str, str]):
    res = client.get("/api/users", headers=auth_headers)
    assert res.status_code == 200


def test_get_user_by_id(client: TestClient, auth_headers: dict[str, str]):
    res = client.get("/api/users/1", headers=auth_headers)
    print(res.json())
    print("res.json()")
    assert res.status_code == 200


def test_get_user_not_found(client: TestClient, auth_headers: dict[str, str]):
    res = client.get("/api/users/999", headers=auth_headers)
    assert res.status_code == 404


def test_update_user(client: TestClient, auth_headers: dict[str, str]):
    res = client.put("/api/users/1", json={
            "email": "harold@gmail.com"
        },
        headers=auth_headers)
    assert res.status_code == 200
    assert res.json()["email"] == "harold@gmail.com"

def test_delete_user(client: TestClient, auth_headers: dict[str, str]):
    client.post("/api/users", json={
        "name": "harold",
        "email": "harold@pokemon.co",
        "password": "Clave1234*"
    }, headers=auth_headers)
    res_new_user = client.post("/api/users/token", data={
        "username": "harold@pokemon.co", "password": "Clave1234*"
    })
    res = client.delete("/api/users/2", headers={"Authorization": f"Bearer {res_new_user.json()['access_token']}"})
    assert res.status_code == 204