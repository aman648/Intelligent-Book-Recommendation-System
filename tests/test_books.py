def test_book_crud(client):
    r=client.post("/api/books",json={"title":"Test Book","author":"A","genre":"Mystery","description":"A clue."})
    assert r.status_code==201
    bid=r.json["data"]["id"]
    assert client.get(f"/api/books/{bid}").status_code==200
    assert client.put(f"/api/books/{bid}",json={"title":"Updated"}).status_code==200
    assert client.delete(f"/api/books/{bid}").status_code==200
def test_invalid_book(client):
    assert client.post("/api/books",json={"title":"Missing"}).status_code==400
