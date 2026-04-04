import requests
from config import BASE_URL
from utils import load_test_data, assert_status, assert_json_contains, assert_json_value


def test_successful_registration():
    """Test successful user registration."""
    data = load_test_data("registration.json")
    response = requests.post(BASE_URL + "api/register", json=data)
    assert response.status_code in [200, 201], f"Got {response.status_code}"
    if response.status_code == 200:
        assert_json_contains(response, ["id", "token"])


def test_unsuccessful_registration():
    """Test registration with missing password."""
    payload = {"email": "testemail@pytest.com"}
    response = requests.post(BASE_URL + "api/register", json=payload)
    assert response.status_code in [400, 401], f"Got {response.status_code}"
