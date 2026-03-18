import requests
import pytest

BASE_URL = "https://restful-booker.herokuapp.com/booking"


@pytest.fixture(scope="module")
def booking_id():
    payload = {
        "firstname": "Test33",
        "lastname": "Test123",
        "totalprice": 123,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-04-01",
            "checkout": "2026-04-10"
        },
            "additionalneeds": "Breakfast"
    }

    response = requests.post(BASE_URL, json=payload)
    new_id = response.json()["bookingid"]
    yield new_id

def test_get_booking(booking_id):
    response = requests.get(f"{BASE_URL}/{booking_id}")
    assert response.status_code == 200
    assert response.json()["firstname"] == "Test33"

def test_update_booking(booking_id):
    auth_res = requests.post("https://restful-booker.herokuapp.com/auth",
                             json={"username": "admin", "password": "password123"})
    token = auth_res.json()["token"]

    updated_payload = {
        "firstname": "updatedFirstName",
        "lastname": "Test123",
        "totalprice": 123,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-04-01",
            "checkout": "2026-04-10"
        },
            "additionalneeds": "Breakfast"
    }

    headers = {"Cookie": f"token={token}"}
    response = requests.put(f"{BASE_URL}/{booking_id}", json=updated_payload, headers=headers)

    assert response.status_code == 200
    assert response.json()["firstname"] == "updatedFirstName"


def test_delete_booking(booking_id):
    auth_res = requests.post("https://restful-booker.herokuapp.com/auth",
                             json={"username": "admin", "password": "password123"})
    token = auth_res.json()["token"]

    headers = {"Cookie": f"token={token}"}
    response = requests.delete(f"{BASE_URL}/{booking_id}", headers=headers)

    assert response.status_code == 201

