# API Testing Framework with Pytest

A beginner-friendly API testing framework built with Python, Pytest, and Requests.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
python -m pytest Tests

# Generate Allure report
python -m pytest Tests --alluredir=allure-results

# Open report in browser
allure serve allure-results
```

---

## Project Structure

```
API-Testing-Pytest/
├── config.py          # Configuration (base URL, timeout)
├── utils.py          # Helper functions
├── requirements.txt  # Python dependencies
├── Tests/            # Test files
│   ├── test_users.py
│   ├── test_registration.py
│   ├── test_authentication.py
│   ├── test_all_http_methods.py
│   └── test_api_chaining.py
└── TestData/         # JSON test data files
    ├── user.json
    ├── login.json
    ├── registration.json
    └── update_user.json
```

---

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Allure CLI (Required for Reports)

Allure requires two components:
- **allure-pytest** (Python package) - already in requirements.txt
- **allure** (command-line tool) - needs separate installation

**Option 1: npm (Recommended for Windows with Node.js):**
```bash
npm install -g allure-commandline
```

**Option 2: Windows via Scoop:**
```bash
scoop install allure
```

**Option 3: Windows via Chocolatey:**
```bash
choco install allure
```

**Option 4: Windows Manual Installation:**
1. Download from https://github.com/allure-framework/allure2/releases
2. Extract to a folder (e.g., `C:\allure`)
3. Add to PATH: Add `C:\allure\bin` to your system PATH

**Verify Installation:**
```bash
allure --version
```

---

## Configuration

### Changing the Base URL

Edit `config.py`:

```python
# config.py
BASE_URL = "https://reqres.in/"  # Change to your API URL
TIMEOUT = 30                     # Request timeout in seconds
```

---

## Running Tests

### Basic Commands

```bash
# Run all tests
python -m pytest Tests

# Run specific test file
python -m pytest Tests/test_users.py

# Run specific test
python -m pytest Tests/test_users.py::test_fetch_user

# Run with verbose output
python -m pytest Tests -v

# Run tests in parallel
python -m pytest Tests -n auto
```

---

## Generating Reports

### Allure Report

Allure provides detailed test reports with features, stories, and step-by-step execution logs.

```bash
# Run tests and generate results
python -m pytest Tests --alluredir=allure-results

# Serve report (opens in browser)
allure serve allure-results

# Generate static report
allure generate allure-results -o allure-report

# Open static report
allure open allure-report
```

### Allure Features Used

| Label | Usage |
|-------|-------|
| `@allure.feature("Name")` | Groups tests by feature |
| `@allure.story("Name")` | Groups tests by user story |
| `@allure.step("Description")` | Add detailed steps in report |
| `@allure.severity(Level)` | Mark test priority (CRITICAL/NORMAL) |

---

## Writing Your First Test

### Basic Test Structure

```python
import allure
import requests
from config import BASE_URL
from utils import load_test_data, assert_status, assert_json_value

@allure.feature("User Management")
@allure.story("Fetch Users")
def test_fetch_user():
    """Test fetching a single user."""
    with allure.step("Send GET request"):
        response = requests.get(BASE_URL + "api/users/2")
    
    with allure.step("Verify response"):
        assert response.status_code == 200
        assert_json_value(response, "data.first_name", "Janet")
```

### Using Test Data

```python
@allure.feature("User Management")
@allure.story("Create User")
def test_create_user():
    """Test creating a new user."""
    with allure.step("Load test data"):
        user_data = load_test_data("user.json")
    
    with allure.step("Send POST request"):
        response = requests.post(BASE_URL + "api/users", json=user_data)
    
    with allure.step("Verify created"):
        assert response.status_code == 201
```

---

## Available Helper Functions

| Function | Usage |
|----------|-------|
| `load_test_data(filename)` | Load JSON from TestData folder |
| `assert_status(response, 200)` | Assert status code |
| `assert_json_value(response, "id", 1)` | Assert JSON key value |
| `assert_json_contains(response, ["id", "name"])` | Assert keys exist |
| `assert_json_path(response, "data.id", 1)` | Assert JSONPath value |

---

## Test Data

### Creating Test Data Files

Create JSON files in the `TestData/` folder:

```json
// TestData/user.json
{
    "name": "John Doe",
    "job": "Engineer"
}
```

### Loading Test Data

```python
from utils import load_test_data

data = load_test_data("user.json")  # Returns dict
```

---

## API Chaining

API chaining means using data from one API call in subsequent calls.

### Example: Login then use token

```python
@allure.feature("Authentication")
@allure.story("Login and Access")
def test_login_then_access():
    """Login and use token for subsequent requests."""
    with allure.step("Login to get token"):
        login_data = load_test_data("login.json")
        login_response = requests.post(BASE_URL + "api/login", json=login_data)
        token = login_response.json().get("token")
    
    with allure.step("Use token for API call"):
        user_response = requests.get(
            BASE_URL + "api/users/2",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert user_response.status_code == 200
```

### Example: Create then update then delete

```python
@allure.feature("API Chaining")
@allure.story("Full CRUD")
def test_create_update_delete():
    """Create, update, then delete a resource."""
    # Create
    create_resp = requests.post(BASE_URL + "api/users", json={"name": "Test"})
    user_id = create_resp.json().get("id")
    
    # Update
    update_resp = requests.put(f"{BASE_URL}api/users/{user_id}", json={"name": "Updated"})
    
    # Delete
    delete_resp = requests.delete(f"{BASE_URL}api/users/{user_id}")
    assert delete_resp.status_code == 204
```

---

## HTTP Methods Reference

| Method | Purpose | Example |
|--------|---------|---------|
| GET | Retrieve data | `requests.get(url)` |
| POST | Create new resource | `requests.post(url, json=data)` |
| PUT | Replace resource | `requests.put(url, json=data)` |
| PATCH | Partial update | `requests.patch(url, json=data)` |
| DELETE | Remove resource | `requests.delete(url)` |
| OPTIONS | Check allowed methods | `requests.options(url)` |
| HEAD | Get headers only | `requests.head(url)` |

---

## Authentication Examples

### Bearer Token

```python
headers = {"Authorization": f"Bearer {token}"}
response = requests.get(url, headers=headers)
```

### Basic Auth

```python
from requests.auth import HTTPBasicAuth
response = requests.get(url, auth=HTTPBasicAuth('user', 'pass'))
```

### API Key in Header

```python
headers = {"X-API-Key": "your-key"}
response = requests.get(url, headers=headers)
```

### API Key as Query Parameter

```python
params = {"api_key": "your-key"}
response = requests.get(url, params=params)
```

---

## Common Issues

### 1. ModuleNotFoundError: No module named 'config'

This happens when Python can't find the project modules. Use `python -m pytest` instead of `pytest`:

```bash
# Instead of:
pytest Tests

# Use:
python -m pytest Tests
```

### 2. Allure command not recognized

If you get `allure: The term 'allure' is not recognized`, you need to install the Allure CLI. See the Installation section above.

### 3. Test data file not found

Ensure JSON files are in the `TestData/` folder.

### 4. Want to test your own API?

Edit `config.py`:
```python
BASE_URL = "https://your-api.com/"
```

---

## Best Practices

1. **Use python -m pytest** - Ensures Python adds project root to path
2. **Keep tests simple** - Each test should verify one thing
3. **Use meaningful names** - `test_create_user()` not `test1()`
4. **Use test data files** - Keep test data separate from code
5. **Use Allure labels** - Add `@allure.feature`, `@allure.story`, `@allure.step`
6. **Generate reports** - Use Allure for detailed documentation

---

## Test Files Included

| File | Description |
|------|-------------|
| `test_users.py` | GET, POST, DELETE examples with @feature/@story |
| `test_registration.py` | POST with validation |
| `test_all_http_methods.py` | PUT, PATCH, OPTIONS, HEAD |
| `test_authentication.py` | Bearer, Basic, API Key with @severity |
| `test_api_chaining.py` | Multiple API calls with @step |

---

## Allure Report Labels

### Feature and Story

```python
@allure.feature("User Management")
@allure.story("Create User")
def test_create_user():
    ...
```

### Severity

```python
@allure.severity(allure.severity_level.CRITICAL)
def test_critical_test():
    ...

@allure.severity(allure.severity_level.NORMAL)
def test_normal_test():
    ...
```

### Steps

```python
def test_example():
    with allure.step("Step 1: Do something"):
        # code
    
    with allure.step("Step 2: Verify result"):
        # code
```

---

## Learn More

- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Documentation](https://docs.qameta.io/allure/)
- [Requests Library](https://docs.python-requests.org/)
