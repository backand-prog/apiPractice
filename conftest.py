import pytest
import requests

@pytest.fixture(scope="session")
def auth_token():
    url = "https://restful-booker.herokuapp.com/auth"
    payload = {
        "username": "admin",
        "password": "password123",
    }
    response = requests.post(url, json=payload)
    token = response.json()["token"]
    return token
