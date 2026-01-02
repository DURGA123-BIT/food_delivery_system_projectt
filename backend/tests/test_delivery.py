from tests.utils import register_user, login_user

def test_assign_delivery(client):
    email = "adminuser@example.com"
    password = "admin123"

    register_user(client, email, password, "admin")
    token = login_user(client, email, password)

    res = client.post(
        "/assign/1",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code in (200, 404)
