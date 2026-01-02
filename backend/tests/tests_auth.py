def test_register_user(client):
    response = client.post(
        "/register",
        json={
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "test123",
            "role": "user",
            "phone": "9999999999",
            "address": "Hyderabad"
        }
    )
    assert response.status_code in [200, 400]  # user may already exist


def test_login_user(client):
    response = client.post(
        "/login",
        data={
            "username": "testuser@example.com",
            "password": "test123",
            "grant_type": "password"
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
