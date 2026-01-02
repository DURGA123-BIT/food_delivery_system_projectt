def register_user(client, email, password, role):
    client.post(
        "/register",
        json={
            "name": "Test User",
            "email": email,
            "password": password,
            "role": role,
            "phone": "9999999999",
            "address": "Hyderabad"
        }
    )


def login_user(client, email, password):
    res = client.post(
        "/login",
        data={
            "username": email,
            "password": password,
            "grant_type": "password"
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        }
    )

    assert res.status_code == 200, res.text
    return res.json()["access_token"]
