"""
Utility functions for API testing.
Simple and beginner-friendly helpers.
"""
import json
import requests
from pathlib import Path
from config import TEST_DATA_DIR, DEFAULT_HEADERS, get_timeout


def load_test_data(filename):
    """Load JSON data from TestData folder."""
    filepath = TEST_DATA_DIR / filename
    with open(filepath, "r") as f:
        return json.load(f)


def assert_status(response, expected):
    """Assert response status code equals expected."""
    assert response.status_code == expected, f"Expected {expected}, got {response.status_code}"


def assert_json_value(response, key, expected):
    """Assert JSON response has expected value at key."""
    data = response.json()
    actual = data.get(key)
    assert actual == expected, f"Expected {key}={expected}, got {actual}"


def assert_json_contains(response, keys):
    """Assert response contains all specified keys."""
    data = response.json()
    missing = [k for k in keys if k not in data]
    assert not missing, f"Missing keys: {missing}"


def assert_json_path(response, path, expected):
    """Assert value at JSONPath equals expected."""
    import jsonpath
    data = response.json()
    result = jsonpath.jsonpath(data, path)
    assert result and result[0] == expected, f"Path '{path}' = {result[0] if result else 'not found'}, expected {expected}"
