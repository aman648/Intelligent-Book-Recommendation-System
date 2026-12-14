def test_rating_validation_and_duplicate(client,sample):
    payload={"user_id":sample["user"],"book_id":sample["other"],"rating":4}
    assert client.post("/api/ratings",json=payload).status_code==201
    assert client.post("/api/ratings",json=payload).status_code==409
    assert client.post("/api/ratings",json={**payload,"book_id":999,"rating":6}).status_code==400
    assert client.get(f"/api/ratings/user/{sample['user']}").status_code==200
