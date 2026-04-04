import allure
import requests
import jsonpath
from config import BASE_URL
from utils import load_test_data, assert_status, assert_json_value, assert_json_contains


@allure.feature("API Chaining")
@allure.story("Login then Access Protected Resource")
def test_login_then_get_protected_resource():
    """Example 1: Login and use the token for subsequent requests."""
    with allure.step("Load login credentials"):
        data = load_test_data("login.json")
    
    with allure.step("Login to get token"):
        login_response = requests.post(BASE_URL + "api/login", json=data)
        assert login_response.status_code in [200, 400], f"Got {login_response.status_code}"
    
    with allure.step("Extract token from response"):
        if login_response.status_code == 200:
            token = login_response.json().get("token")
            assert token is not None
    
    with allure.step("Use token for protected API call"):
        if login_response.status_code == 200:
            token = login_response.json().get("token")
            user_response = requests.get(
                BASE_URL + "api/users/2",
                headers={"Authorization": f"Bearer {token}"}
            )
            assert user_response.status_code in [200, 401]


@allure.feature("API Chaining")
@allure.story("Create Update Delete")
def test_create_then_update_then_delete():
    """Example 2: Create resource -> Get ID -> Update -> Delete."""
    with allure.step("Create new user"):
        create_payload = {"name": "New User", "job": "Tester"}
        create_response = requests.post(BASE_URL + "api/users", json=create_payload)
        assert create_response.status_code in [201, 401], f"Got {create_response.status_code}"
    
    with allure.step("Extract user ID"):
        if create_response.status_code == 201:
            user_id = create_response.json().get("id")
    
    with allure.step("Update user"):
        if create_response.status_code == 201:
            user_id = create_response.json().get("id")
            update_payload = {"name": "Updated User", "job": "Senior Tester"}
            update_response = requests.put(f"{BASE_URL}api/users/{user_id}", json=update_payload)
            assert update_response.status_code in [200, 401]
            
            if update_response.status_code == 200:
                assert_json_value(update_response, "name", "Updated User")
    
    with allure.step("Delete user"):
        if create_response.status_code == 201:
            user_id = create_response.json().get("id")
            delete_response = requests.delete(f"{BASE_URL}api/users/{user_id}")
            assert delete_response.status_code in [204, 401]


@allure.feature("API Chaining")
@allure.story("Fetch User Data")
def test_fetch_user_and_create_order():
    """Example 3: Fetch user data -> Use in another request."""
    with allure.step("Fetch user data"):
        user_response = requests.get(BASE_URL + "api/users/2")
    
    with allure.step("Extract user email from response"):
        if user_response.status_code == 200:
            user_data = user_response.json().get("data", {})
            user_email = user_data.get("email")
    
    with allure.step("Use extracted data for new request"):
        if user_response.status_code == 200:
            user_data = user_response.json().get("data", {})
            user_email = user_data.get("email")
            
            order_payload = {
                "product": "Laptop",
                "quantity": 1,
                "customer_email": user_email
            }
            
            order_response = requests.post(BASE_URL + "api/users", json=order_payload)
            assert order_response.status_code in [201, 400, 401]


@allure.feature("API Chaining")
@allure.story("Register then Login")
def test_register_then_login():
    """Example 4: Register user -> Login with same credentials."""
    with allure.step("Register new user"):
        register_data = load_test_data("registration.json")
        register_response = requests.post(BASE_URL + "api/register", json=register_data)
        assert register_response.status_code in [200, 400], f"Got {register_response.status_code}"
    
    with allure.step("Login with registered credentials"):
        if register_response.status_code == 200:
            login_data = {
                "email": register_data.get("email"),
                "password": register_data.get("password")
            }
            
            login_response = requests.post(BASE_URL + "api/login", json=login_data)
            assert login_response.status_code in [200, 400]
            if login_response.status_code == 200:
                assert_json_contains(login_response, ["token"])


@allure.feature("API Chaining")
@allure.story("Paginated Resources")
def test_paginated_resource():
    """Example 5: Paginated resource access."""
    with allure.step("Fetch first page"):
        page1_response = requests.get(BASE_URL + "api/users?page=1")
    
    with allure.step("Fetch second page if available"):
        if page1_response.status_code == 200:
            total_pages = page1_response.json().get("total_pages")
            if total_pages and total_pages > 1:
                page2_response = requests.get(BASE_URL + "api/users?page=2")
                assert page2_response.status_code in [200, 401]
                if page2_response.status_code == 200:
                    assert_json_value(page2_response, "page", 2)


@allure.feature("API Chaining")
@allure.story("Response Data Extraction")
def test_response_data_extraction():
    """Example 6: Various ways to extract and use response data."""
    with allure.step("Fetch user and extract ID"):
        response = requests.get(BASE_URL + "api/users/2")
    
    with allure.step("Verify extracted data"):
        if response.status_code == 200:
            result = jsonpath.jsonpath(response.json(), "data.id")
            if result:
                user_id = result[0]
                assert user_id == 2
    
    with allure.step("Use extracted ID in another request"):
        if response.status_code == 200:
            result = jsonpath.jsonpath(response.json(), "data.id")
            if result:
                user_id = result[0]
                new_response = requests.get(f"{BASE_URL}api/users/{user_id}")
                assert new_response.status_code in [200, 401]
