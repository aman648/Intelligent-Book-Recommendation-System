def test_list_users(client, sample):
    response = client.get("/api/users")

    assert response.status_code == 200
    assert response.json["success"] is True
    assert len(response.json["data"]) == 2
    assert response.json["meta"]["total"] == 2
    assert all("password_hash" not in user for user in response.json["data"])


def test_get_and_search_users(client, sample):
    assert client.get("/api/users/" + str(sample["user"])).status_code == 200

    response = client.get("/api/users?q=reader2")
    assert response.status_code == 200
    assert len(response.json["data"]) == 1
    assert response.json["data"][0]["username"] == "reader2"


def test_invalid_user_pagination(client):
    response = client.get("/api/users?page=not-a-number")
    assert response.status_code == 400
