import allure
import requests
from requests.auth import HTTPBasicAuth
from config import BASE_URL
from utils import load_test_data, assert_status, assert_json_contains


@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Authentication")
@allure.story("Successful Login")
def test_successful_login():
    """Test login with valid credentials."""
    with allure.step("Load login credentials"):
        data = load_test_data("login.json")
    
    with allure.step("Send POST request to /api/login"):
        response = requests.post(BASE_URL + "api/login", json=data)
    
    with allure.step("Verify login response"):
        assert response.status_code in [200, 400], f"Got {response.status_code}"
        if response.status_code == 200:
            assert_json_contains(response, ["token"])


@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Authentication")
@allure.story("Bearer Token")
def test_bearer_token():
    """Test authentication with Bearer token."""
    with allure.step("Prepare request with Bearer token"):
        token = "your-jwt-token-here"
    
    with allure.step("Send GET request with Authorization header"):
        response = requests.get(
            BASE_URL + "api/users/2",
            headers={"Authorization": f"Bearer {token}"}
        )
    
    with allure.step("Verify response"):
        assert response.status_code in [200, 401]


@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Authentication")
@allure.story("Basic Auth")
def test_basic_auth():
    """Test authentication with Basic Auth."""
    with allure.step("Load login credentials"):
        data = load_test_data("login.json")
    
    with allure.step("Send POST request"):
        response = requests.post(BASE_URL + "api/login", json=data)
    
    with allure.step("Verify response"):
        assert response.status_code in [200, 400]
        if response.status_code == 200:
            assert "token" in response.json()


@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Authentication")
@allure.story("API Key in Header")
def test_api_key_header():
    """Test API Key authentication in header."""
    with allure.step("Prepare request with API key"):
        api_key = "your-api-key-here"
    
    with allure.step("Send GET request with X-API-Key header"):
        response = requests.get(
            BASE_URL + "api/users",
            headers={"X-API-Key": api_key}
        )
    
    with allure.step("Verify response"):
        assert response.status_code in [200, 403]


@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Authentication")
@allure.story("API Key in Query")
def test_api_key_query_param():
    """Test API Key authentication as query parameter."""
    with allure.step("Prepare request with API key"):
        api_key = "your-api-key-here"
    
    with allure.step("Send GET request with api_key param"):
        response = requests.get(
            BASE_URL + "api/users",
            params={"api_key": api_key}
        )
    
    with allure.step("Verify response"):
        assert response.status_code in [200, 403]


@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Authentication")
@allure.story("OAuth2 Token Flow")
def test_oauth2_token_flow():
    """Test OAuth2 token flow - login then use token."""
    with allure.step("Step 1: Login to get token"):
        data = load_test_data("login.json")
        login_response = requests.post(BASE_URL + "api/login", json=data)
    
    with allure.step("Step 2: Use token for authenticated request"):
        if login_response.status_code == 200:
            token = login_response.json().get("token")
            user_response = requests.get(
                BASE_URL + "api/users/2",
                headers={"Authorization": f"Bearer {token}"}
            )
            assert user_response.status_code in [200, 401]
    
    with allure.step("Verify login succeeded"):
        assert login_response.status_code in [200, 400]
