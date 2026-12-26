from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.json == {"status": "healthy"}
    assert response.status_code == 200

def test_index():
    client = app.test_client()
    response = client.get("/")
    assert "hostname" in response.json
    assert "user" in response.json
    assert "userid" in response.json
    assert "version" in response.json
    assert response.status_code == 200

