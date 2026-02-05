import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_posts_status_and_count():
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_create_post_schema_validation():
    payload = {
        "title": "SDET Automation",
        "body": "API testing framework",
        "userId": 1
    }

    response = requests.post(f"{BASE_URL}/posts", json=payload)
    body = response.json()

    assert response.status_code == 201
    assert "title" in body
    assert "body" in body
    assert "userId" in body
