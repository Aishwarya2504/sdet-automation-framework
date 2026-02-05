import requests

def test_api_and_ui_data_availability():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status_code == 200
    assert "title" in response.json()
