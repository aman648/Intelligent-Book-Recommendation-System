def test_recommendations(client,sample):
    assert client.get(f"/api/recommendations/similar/{sample['book']}").status_code==200
    assert client.get("/api/recommendations/popular").status_code==200
    assert client.get("/api/recommendations/trending").status_code==200
    assert client.get(f"/api/recommendations/user/{sample['user']}").status_code==200
    assert client.get(f"/api/recommendations/hybrid/{sample['user']}").status_code==200
