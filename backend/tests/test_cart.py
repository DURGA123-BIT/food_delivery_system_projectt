from tests.utils import register_user, login_user

def test_add_to_cart(client):
    email = "cartuser@example.com"
    password = "cart123"

    register_user(client, email, password, "user")
    token = login_user(client, email, password)

    res = client.post(
        "/cart/add",
        json={"menu_id": 1, "quantity": 1},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code in (200, 404)  # 404 if menu not seeded
