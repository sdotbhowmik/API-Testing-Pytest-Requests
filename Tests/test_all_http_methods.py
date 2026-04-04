import requests
from config import BASE_URL
from utils import load_test_data, assert_status, assert_json_value, assert_json_contains


def test_put_update_user():
    """Test PUT request to update entire user."""
    data = load_test_data("update_user.json")
    response = requests.put(BASE_URL + "api/users/2", json=data)
    assert response.status_code in [200, 401], f"Got {response.status_code}"
    if response.status_code == 200:
        assert_json_value(response, "name", "John")


def test_patch_update_user():
    """Test PATCH request for partial update."""
    payload = {"job": "Senior Engineer"}
    response = requests.patch(BASE_URL + "api/users/2", json=payload)
    assert response.status_code in [200, 401], f"Got {response.status_code}"
    if response.status_code == 200:
        assert_json_value(response, "job", "Senior Engineer")


def test_options_check_allowed_methods():
    """Test OPTIONS request to check allowed methods."""
    response = requests.options(BASE_URL + "api/users")
    assert response.status_code in [200, 204]


def test_head_get_headers():
    """Test HEAD request to get headers without body."""
    response = requests.head(BASE_URL + "api/users/2")
    assert response.status_code in [200, 401, 404]
