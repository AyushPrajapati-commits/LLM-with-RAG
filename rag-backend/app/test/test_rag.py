def test_simple_query(client):
    response = client.post(
        "/api/chat",
        json={"question": "What is this document about?"}
    )
    assert response.status_code == 200