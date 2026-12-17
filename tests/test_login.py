def test_login_returns_token(client):
    register = client.post(
        "/auth/register",
        json={"email": "hina@x.com", "full_name": "Hina", "password": "hina12345"},
    )
    response = client.post(
        "/auth/login", json={"email": "hina@x.com", "password": "hina12345"}
    )
    assert response.status_code == 200
    body = response.json()
    assert "access_token" in body
    assert body["token_type"] == "bearer"
    assert register.status_code == 201


def test_login_wrong_password_returns_401(client):
    register = client.post(
        "/auth/register",
        json={"email": "hina@x.com", "full_name": "Hina", "password": "hina12345"},
    )
    response = client.post(
        "/auth/login", json={"email": "hina@x.com", "password": "hina55512345"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"
    assert register.status_code == 201


def test_login_unknown_email_returns_401(client):
    response = client.post(
        "/auth/login", json={"email": "ghost@x.com", "password": "hina12345"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"
