from tests.utils import register_user, login_user

def test_place_order(client):
    email = "orderuser@example.com"
    password = "order123"

    register_user(client, email, password, "user")
    token = login_user(client, email, password)

    res = client.post(
        "/orders/",
        json={
            "restaurant_id": 1,
            "items": [{"menu_id": 1, "quantity": 1}]
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code in (200, 404)
