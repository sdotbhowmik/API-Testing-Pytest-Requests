import allure
import requests
import jsonpath
from config import BASE_URL
from utils import load_test_data, assert_status, assert_json_value, assert_json_contains, assert_json_path


@allure.feature("User Management")
@allure.story("Fetch Single User")
def test_fetch_user():
    """Test fetching a single user."""
    with allure.step("Send GET request to /api/users/2"):
        response = requests.get(BASE_URL + "api/users/2")
    
    with allure.step("Verify response status"):
        assert response.status_code in [200, 201], f"Got status {response.status_code}"
    
    if response.status_code == 200:
        with allure.step("Verify user data"):
            assert_json_path(response, "data.first_name", "Janet")
            assert_json_path(response, "data.id", 2)


@allure.feature("User Management")
@allure.story("Fetch User List")
def test_fetch_users_list():
    """Test fetching list of users."""
    with allure.step("Send GET request to /api/users"):
        response = requests.get(BASE_URL + "api/users?page=2")
    
    with allure.step("Verify response"):
        if response.status_code == 200:
            assert_json_value(response, "page", 2)
            assert_json_contains(response, ["data", "page", "per_page"])


@allure.feature("User Management")
@allure.story("Create User")
def test_create_user():
    """Test creating a new user."""
    with allure.step("Load test data"):
        user_data = load_test_data("user.json")
    
    with allure.step("Send POST request to /api/users"):
        response = requests.post(BASE_URL + "api/users", json=user_data)
    
    with allure.step("Verify user created"):
        assert response.status_code in [200, 201], f"Got status {response.status_code}"
        if response.status_code == 201:
            assert_json_value(response, "name", "Ashish")


@allure.feature("User Management")
@allure.story("Delete User")
def test_delete_user():
    """Test deleting a user."""
    with allure.step("Send DELETE request to /api/users/2"):
        response = requests.delete(BASE_URL + "api/users/2")
    
    with allure.step("Verify user deleted"):
        assert response.status_code in [200, 204], f"Got status {response.status_code}"
